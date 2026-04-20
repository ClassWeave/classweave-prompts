#!/usr/bin/env python3
"""
Extract & sanitize user prompts from Claude Code (.jsonl) and SpecStory (.md)
into the classweave-prompts repository structure.

This is the exact script used to generate the contents of `bridge/`, `client/`,
`host/`, `general/` from raw conversation logs.  It is published in the repo
so others can reproduce the extraction on their own logs:

    python3 tools/extract_prompts.py \
        --claude-dir <path-to-claude-code-projects-dir> \
        --specstory-dir <path-to-.specstory/history> \
        --out .

Sanitization handles:

- Aliyun AccessKey / SecretKey
- Apple Developer Team ID
- JWT / OIDC tokens
- Generic ACCESS_KEY=… / SECRET=… patterns
- Email / phone numbers
- macOS user paths (/Users/<name>/…)
- Android local SDK paths

If you discover additional sensitive patterns in your own logs, extend
``SECRET_PATTERNS`` below.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

OUT_SCOPES = ["bridge", "client", "host", "general"]


# ---------- sanitization ----------

# --- Generic sanitization patterns (safe to ship publicly) ----------------
#
# Project-specific literal secrets MUST NOT be hard-coded here. Instead,
# put them in a gitignored ``tools/secrets.local.json`` (see
# ``tools/secrets.example.json`` for the schema) and they will be loaded at
# runtime and merged into ``SECRET_PATTERNS`` below.
SECRET_PATTERNS: list[tuple[re.Pattern, str]] = [
    # Aliyun AccessKey ID — the "LTAI…" prefix is documented & non-secret
    (re.compile(r"LTAI[0-9A-Za-z]{16,30}"), "<REDACTED_ALIYUN_AK>"),
    # JWT / OIDC tokens
    (re.compile(r"eyJ[A-Za-z0-9_\-\.]{120,}"), "<REDACTED_JWT>"),
    # GitHub PATs
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "<REDACTED_GH_TOKEN>"),
    # Generic ACCESS_KEY=… / SECRET=… env values
    (re.compile(r"(ACCESS_?KEY[_A-Z0-9]*\s*[=:]\s*)[\"']?[A-Za-z0-9/+=_\-]{16,}[\"']?"),
     r"\1<REDACTED>"),
    (re.compile(r"(SECRET[_A-Z0-9]*\s*[=:]\s*)[\"']?[A-Za-z0-9/+=_\-]{16,}[\"']?"),
     r"\1<REDACTED>"),
    (re.compile(r"(BEARER\s+)[A-Za-z0-9_\-\.]{20,}", re.IGNORECASE),
     r"\1<REDACTED>"),
    # PII
    (re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}"),
     "<email>"),
    (re.compile(r"\b1[3-9]\d{9}\b"), "<phone>"),
    # Local user paths
    (re.compile(r"/Users/[A-Za-z0-9_\-]+"), "~"),
    (re.compile(r"sdk\.dir\s*=\s*\S+"), "sdk.dir=<LOCAL_ANDROID_SDK_PATH>"),
]


def load_local_secrets(path: Path) -> None:
    """Merge user-provided literal secrets from a gitignored JSON file.

    Schema:
        {
          "literals": [
            {"pattern": "<exact-string>", "replacement": "<REDACTED_FOO>"},
            ...
          ]
        }
    """
    if not path.exists():
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    for entry in data.get("literals", []):
        pat = entry.get("pattern")
        repl = entry.get("replacement", "<REDACTED>")
        if not pat:
            continue
        SECRET_PATTERNS.append((re.compile(re.escape(pat)), repl))


def sanitize(text: str) -> str:
    if not text:
        return text
    for pat, repl in SECRET_PATTERNS:
        text = pat.sub(repl, text)
    return text


# ---------- scope classification ----------

SCOPE_KEYWORDS = {
    "bridge": [
        "classweave-bridge", "class-weave/classweave-bridge",
        "bridge", "rfcomm", "wi-fi aware", "wifi aware", "orangepi",
        "kotlin", "android sdk", "rfcomm", "adb reverse",
    ],
    "client": [
        "classweave-client", "flutter", "dart", "riverpod",
        "freezed", "multipeerconnectivity", "mpc", "ios runner",
        "pubspec", "platform channel",
    ],
    "host": [
        "classweave-host", "swift", "swiftui", "macos", "applescript",
        "powerpoint", "ppt", "oss upload",
    ],
}

# Sessions whose first ~1200 chars match BOTH a topic keyword AND a context
# keyword are skipped entirely. This is how we keep the archive focused on
# the four code repos (bridge / client / host / prompts) and drop content
# that lives in sibling repos that are NOT open-sourced (e.g. the website).
#
# Each rule is `(topic_kws, context_kws, anti_kws)`:
#   - both `topic_kws` AND `context_kws` must hit to consider the session
#     for skipping;
#   - if any `anti_kws` also hits, the skip is **vetoed**.
# This protects meta-discussions (e.g. an open-sourcing prompt that lists
# `@classweave-website` purely as historical context) from being thrown out.
SKIP_RULES: list[tuple[set[str], set[str], set[str]]] = [
    (  # ClassWeave 官网（不再随主仓库同步开源）
        {"website", "网站", "vercel", "next.js", "nextjs", "tailwind",
         "landing", "hero", "首页视觉", "落地页"},
        {"@classweave-website", "classweave-website", "vercel",
         "bbdc.cn", "127.0.0.1:3000", "homepage-visual",
         "website-style", "首页视觉"},
        set(),
    ),
    (  # 开源化 meta-prompts：仓库本身不再保留"如何开源 / 加 git remote
       # / 改 LICENSE / 脱敏"这类与产品本体无关的过程记录。
       # 强制需要 @opensource 路径或"脱敏"等强信号，避免误伤普通的
       # "给项目创个 git 仓库 / 完善 .gitignore" 等脚手架会话。
        {"开源", "脱敏", "opensource", "open-source", "open source",
         "apache license", "@opensource"},
        {"@opensource", "/opensource/", "脱敏", "apache license",
         "open-source 协议", "开源协议", "github.com/classweave/"},
        set(),
    ),
    (  # 完全无关的外部项目（最常见原因：Claude Code 在另一个 git 工作树
       # 里跑过会话，但本地 Claude 客户端是同一个，于是会话被一起拉进来）
        {"robotask-proof", "robotask_proof", "rethinklab",
         "fabric-gateway", "hardhat", "lerobot", "gym_hil"},
        {"robotask-proof", "robotask_proof", "rethinklab",
         "/MEM/RoboTask-Proof", "/mem/robotask-proof",
         "github.com/rethinklab"},
        set(),
    ),
]


def should_skip(text: str, hint: str = "") -> bool:
    blob = (hint + "\n" + text[:1200]).lower()
    for topic_kws, context_kws, anti_kws in SKIP_RULES:
        if not any(t in blob for t in topic_kws):
            continue
        if not any(c in blob for c in context_kws):
            continue
        if any(a in blob for a in anti_kws):
            continue
        return True
    return False


def classify(text: str, hint: str = "") -> str:
    blob = (hint + "\n" + text).lower()
    scores = {s: 0 for s in OUT_SCOPES}
    for scope, kws in SCOPE_KEYWORDS.items():
        for kw in kws:
            scores[scope] += blob.count(kw)
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "general"


# ---------- extractors ----------

USER_BLOCK_RE = re.compile(
    r"_\*\*User\*\*_\s*\n+(.*?)(?=\n_\*\*Agent|\n_\*\*User\*\*_|\Z)",
    re.DOTALL,
)
TOOL_USE_RE = re.compile(r"<tool-use[\s\S]*?</tool-use>")


def extract_specstory(path: Path) -> tuple[list[str], dict]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = TOOL_USE_RE.sub("", raw)
    blocks = USER_BLOCK_RE.findall(raw)
    prompts: list[str] = []
    seen: set[str] = set()
    for b in blocks:
        b = b.strip()
        b = re.sub(r"\n+---\s*$", "", b).strip()
        if not b:
            continue
        key = re.sub(r"\s+", " ", b)[:200]
        if key in seen:
            continue
        seen.add(key)
        prompts.append(b)
    m = re.match(r"(\d{4}-\d{2}-\d{2})_(\d{2}-\d{2}(?:-\d{2})?)Z-(.+)\.md$",
                 path.name)
    return prompts, {
        "date": m.group(1) if m else "unknown",
        "slug": (m.group(3) if m else path.stem),
        "source": "specstory",
        "filename": path.name,
    }


def extract_claude(path: Path) -> tuple[list[str], dict]:
    prompts: list[str] = []
    seen: set[str] = set()
    cwd = ""
    first_ts = ""
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            obj = json.loads(line)
        except Exception:
            continue
        if obj.get("type") != "user":
            continue
        msg = obj.get("message") or {}
        if (msg.get("role") or "") != "user":
            continue
        content = msg.get("content")
        if isinstance(content, list):
            text = "\n".join(
                p.get("text", "") for p in content
                if isinstance(p, dict) and p.get("type") == "text"
            )
        elif isinstance(content, str):
            text = content
        else:
            text = ""
        text = text.strip()
        if not text:
            continue
        if text.startswith("[{\"tool_use_id\"") or text.startswith("<tool_use_result>"):
            continue
        if text.startswith("<system-reminder>") or text.startswith("<command-name>"):
            continue
        key = re.sub(r"\s+", " ", text)[:200]
        if key in seen:
            continue
        seen.add(key)
        prompts.append(text)
        if not first_ts:
            first_ts = obj.get("timestamp", "")[:10]
        if not cwd:
            cwd = obj.get("cwd", "") or cwd
    title_seed = ""
    if prompts:
        first_line = next(
            (l.strip() for l in prompts[0].splitlines() if l.strip()), ""
        )
        title_seed = re.sub(r"^[#\-\*\d\.\s]+", "", first_line)[:60]
    return prompts, {
        "date": first_ts or "unknown",
        "slug": title_seed or path.stem,
        "cwd": cwd,
        "source": "claude-code",
        "filename": path.name,
    }


# ---------- writer ----------

PHASE_BUCKETS = [
    ("01-scaffold", "2026-03-18", "2026-03-22"),
    ("02-protocol", "2026-03-23", "2026-03-26"),
    ("03-ui",       "2026-03-27", "2026-04-09"),
    ("04-debug",    "2026-04-10", "2030-12-31"),
]


def phase_for(date_str: str) -> str:
    if not date_str or date_str == "unknown":
        return "00-misc"
    for phase, lo, hi in PHASE_BUCKETS:
        if lo <= date_str <= hi:
            return phase
    return "00-misc"


def slug_clean(s: str) -> str:
    s = re.sub(r"[^A-Za-z0-9_\u4e00-\u9fa5\-]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s[:80] or "untitled"


def write_session(out_root: Path, scope: str, prompts: list[str], meta: dict) -> Path | None:
    if not prompts:
        return None
    phase = phase_for(meta["date"])
    out_dir = out_root / scope / phase
    out_dir.mkdir(parents=True, exist_ok=True)
    base = f"{meta['date']}-{slug_clean(meta['slug'])}.md"
    out = out_dir / base
    title = meta["slug"].replace("-", " ").strip()
    body = [
        "---",
        f'title: "{title}"',
        f"date: {meta['date']}",
        f"scope: {scope}",
        f"phase: {phase}",
        f"source: {meta['source']}",
        f"prompts: {len(prompts)}",
        "---",
        "",
        f"# {title}",
        "",
        f"> 来源：`{meta['source']}`　·　共 {len(prompts)} 条用户提示词。"
        f" 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。",
        "",
    ]
    for i, p in enumerate(prompts, 1):
        p = sanitize(p).strip()
        if not p:
            continue
        body.append(f"## Prompt {i}")
        body.append("")
        body.append("```text")
        body.append(p)
        body.append("```")
        body.append("")
    out.write_text("\n".join(body), encoding="utf-8")
    return out


# ---------- main ----------

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--claude-dir",
                    help="Claude Code projects dir (containing per-project subdirs)")
    ap.add_argument("--specstory-dir",
                    help="SpecStory history dir (.specstory/history)")
    ap.add_argument("--out", default=".",
                    help="Output root (default: current dir)")
    ap.add_argument("--purge", action="store_true",
                    help="Purge existing scope dirs before writing")
    ap.add_argument("--max-date",
                    help="Skip sessions whose first prompt is dated AFTER "
                         "this YYYY-MM-DD (inclusive). Useful for freezing "
                         "the archive at a specific cut-off and excluding "
                         "later, off-scope work.")
    ap.add_argument("--require-cwd-substring",
                    help="For Claude Code sessions only: skip any session "
                         "whose recorded `cwd` does NOT contain this "
                         "(case-insensitive) substring. Use this to keep "
                         "out sessions that live in unrelated repos but "
                         "share the same local Claude Code client.")
    ap.add_argument("--secrets",
                    default=str(Path(__file__).parent / "secrets.local.json"),
                    help="JSON file with project-specific literal secrets to redact")
    args = ap.parse_args()

    load_local_secrets(Path(args.secrets).expanduser())

    out_root = Path(args.out).resolve()
    if args.purge:
        for scope in OUT_SCOPES:
            d = out_root / scope
            if d.exists():
                shutil.rmtree(d)

    written: dict[str, list[Path]] = defaultdict(list)

    max_date = args.max_date or ""
    cwd_required = (args.require_cwd_substring or "").lower()

    if args.specstory_dir:
        sd = Path(args.specstory_dir).expanduser().resolve()
        for md in sorted(sd.glob("*.md")):
            prompts, meta = extract_specstory(md)
            if not prompts:
                continue
            if max_date and meta["date"] != "unknown" and meta["date"] > max_date:
                continue
            joined = "\n".join(prompts)
            if should_skip(joined, hint=meta["slug"]):
                continue
            scope = classify(joined, hint=meta["slug"])
            out = write_session(out_root, scope, prompts, meta)
            if out:
                written[scope].append(out)

    if args.claude_dir:
        cd = Path(args.claude_dir).expanduser().resolve()
        for jsonl in sorted(cd.glob("*/*.jsonl")):
            prompts, meta = extract_claude(jsonl)
            if not prompts:
                continue
            if max_date and meta["date"] != "unknown" and meta["date"] > max_date:
                continue
            cwd_value = (meta.get("cwd") or "").lower()
            if cwd_required and cwd_required not in cwd_value:
                continue
            joined = "\n".join(prompts)
            if should_skip(joined, hint=meta.get("cwd", "")):
                continue
            scope = classify(joined, hint=meta.get("cwd", ""))
            out = write_session(out_root, scope, prompts, meta)
            if out:
                written[scope].append(out)

    for scope in OUT_SCOPES:
        # Two different sessions can collide on the same {date}-{slug}.md
        # filename and overwrite each other, so we dedupe by absolute path
        # before generating the per-scope index.
        files = sorted({p.resolve() for p in written.get(scope, [])},
                       key=lambda p: p.name)
        if not files:
            continue
        scope_dir = out_root / scope
        lines = [
            f"# `{scope}/` — Prompt 索引",
            "",
            f"本目录共 **{len(files)}** 条会话记录，按阶段拆分：",
            "",
        ]
        by_phase: dict[str, list[Path]] = defaultdict(list)
        for f in files:
            by_phase[f.parent.name].append(f)
        for phase in ["01-scaffold", "02-protocol", "03-ui", "04-debug",
                      "00-misc"]:
            if phase not in by_phase:
                continue
            lines.append(f"## {phase}")
            lines.append("")
            for f in sorted(by_phase[phase], key=lambda p: p.name):
                rel = f.relative_to(scope_dir)
                lines.append(f"- [`{rel.as_posix()}`]({rel.as_posix()})")
            lines.append("")
        (scope_dir / "README.md").write_text("\n".join(lines), encoding="utf-8")

    print("Wrote session files:")
    grand_total = 0
    for scope in OUT_SCOPES:
        n = len({p.resolve() for p in written.get(scope, [])})
        grand_total += n
        print(f"  {scope}: {n}")
    print(f"  total: {grand_total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
