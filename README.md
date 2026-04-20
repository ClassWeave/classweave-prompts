<div align="center">
  <h1>ClassWeave Prompts</h1>
  <p><strong>ClassWeave 项目在 Vibe Coding 过程中沉淀的提示词与对话片段</strong></p>
  <p>
    <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-Apache%202.0-blue.svg"></a>
    <img alt="Type" src="https://img.shields.io/badge/type-Prompt%20Archive-7F52FF.svg">
    <img alt="Sessions" src="https://img.shields.io/badge/sessions-62-3DDC84.svg">
  </p>
  <p>
    官方网站：<a href="https://classweave.mem.report/">classweave.mem.report</a>　·　仓库地址：<a href="https://github.com/ClassWeave/classweave-prompts">github.com/ClassWeave/classweave-prompts</a>
  </p>
</div>

`ClassWeave Prompts` 收录了 ClassWeave 课堂多端协同系统在开发过程中，**与 AI
编码助手（Cursor、Claude Code 等）协作时使用的真实用户提示词**。

> **只收录用户消息，不收录助手回复**：助手回复噪声大、且可能含残留敏感信息。
> 用户提示词本身是更具复用价值的"工程素材"——它直接体现了：
> 怎样把模糊需求拆成可被 AI 准确执行的小任务、怎样补充上下文、怎样要返工。

适合的读者：

- **课程 / 教学**：希望了解在真实多端项目（macOS / iOS / Android / Flutter）中
  如何分阶段、分模块地与 AI 协作；
- **AI 工程实践研究者**：希望分析提示词如何随项目阶段演化（脚手架 → 协议
  → UI → 调试）；
- **二次复用者**：希望直接拿走某个"已被实战验证过"的提示词模板（例如
  "Envelope 协议字段约束""USB-TCP 隧道排错""蓝牙 RFCOMM 帧解码"等）。

## 数据来源

| 来源 | 说明 | 数量 |
| --- | --- | --- |
| Cursor `.specstory/history` | Cursor IDE Vibe coding 会话的本地 Markdown 归档 | 61 个有效会话 |
| Claude Code `~/.claude/projects/<repo>` | Claude Code CLI 在每个工程内的 JSONL 会话记录 | 1 个有效会话 |

抽取与脱敏脚本见 [`tools/extract_prompts.py`](tools/extract_prompts.py)。

## 目录结构

```
classweave-prompts/
├── bridge/         classweave-bridge（Android 中继桥接）相关 14 个会话
│   ├── 01-scaffold/
│   └── 02-protocol/
├── client/         classweave-client（Flutter 学生端）相关 27 个会话
│   ├── 01-scaffold/
│   └── 02-protocol/
├── host/           classweave-host（macOS 主控端）相关 16 个会话
│   ├── 01-scaffold/
│   └── 02-protocol/
├── general/        跨项目 / 协议 / 文档 5 个会话
│   ├── 01-scaffold/
│   └── 02-protocol/
├── tools/          抽取与脱敏脚本（可在你自己的 Cursor/Claude Code 日志上复用）
│   └── extract_prompts.py
├── LICENSE         Apache 2.0
└── README.md
```

各 `<scope>/README.md` 是该 scope 的索引页，按阶段排序列出全部会话文件。

## 阶段（phase）划分

| 阶段 | 时间窗 | 典型主题 |
| --- | --- | --- |
| `01-scaffold` | 2026-03-18 — 03-22 | 项目初始化、技术选型、最小可跑通 PoC |
| `02-protocol` | 2026-03-23 — 03-26 | 跨端 Envelope 协议设计、字段对齐、白板 / 弹幕事件流 |
| `03-ui` | 2026-03-27 — 04-09 | Compose / SwiftUI / Flutter UI 实现 |
| `04-debug` | 2026-04-10 — | 联调、断线重连、APK 安装、CI/CD |

> **范围说明**：本仓库聚焦于产品本体（bridge / client / host）的开发提示词。
> 与产品本体无关的两类元会话已**整体剔除**（脚本中的 `SKIP_RULES` 也会
> 在他人复用时自动重新过滤）：
>
> - **官网迭代**：ClassWeave 官网（`classweave-website`）不再随主仓库同步
>   开源，对应约 11 条会话已移除；仍需了解视觉规范的读者可参考下文「外部
>   Skills 引用」中列出的 `frontend-skill`。
> - **开源化 / 脱敏 / 加 Git 仓库**等过程类提示词：是"如何把项目交付出去"
>   而非"如何造出这个项目"，对二次复用价值低，约 4 条会话已移除。

## 外部 Skills 引用

ClassWeave 在与 AI 编码助手协作的全部历史中，**真正被加载过**的 SKILL 只有
两条，**全部集中在官网视觉迭代场景**（相关会话已从本仓库删除，但 Skill
来源本身仍值得在此集中登记）。其他本地装着但**未在 ClassWeave 项目里被
调用过**的 Skill（如 Cursor 自带的 `babysit / canvas / create-rule …`、
Claude marketplace 上的其他 `claude-plugins-official` 插件等）不在登记范围内。

| Skill | 类型 | 用法 | 在哪几次会话被加载 |
| --- | --- | --- | --- |
| [`openai/skills · frontend-skill`](https://github.com/openai/skills/blob/main/skills/.curated/frontend-skill/SKILL.md) | 外部 SKILL.md（GitHub URL） | 用户在 prompt 中以 `@URL` **显式引用** | `2026-03-31` 官网整站重设计（1 次显式引用） |
| `claude-plugins-official · frontend-design` | **Claude Code 自带插件 SKILL**（已通过 `claude plugins install frontend-design` 安装） | Claude Code 看到前端任务时**自动加载**该插件下的 `SKILL.md` | `2026-03-26` 官网 landing / privacy；`2026-03-31` 官网重设计；`2026-04-08` 官网 hero 更新（3 次自动加载）|

> Claude 自带插件的本地路径：
> `~/.claude/plugins/cache/claude-plugins-official/frontend-design/<hash>/skills/frontend-design/SKILL.md`。
> 它的核心是"反 generic AI slop 美学"——拒绝 Inter / 紫色渐变等套路，强调
> 字体个性、留白节奏、单一强视觉锚点。本仓库历史里 3 次自动触发，全部
> 来自 Claude Code（不是 Cursor）。

引用方式（Cursor / Claude Code 通用）：在用户提示词中以 URL 或本地路径
显式 `@` 该 SKILL 文件，让助手在生成代码 / 评审视觉时优先遵守该 Skill 的
约束，而不是自行发挥。例如：

```text
请根据 https://github.com/openai/skills/blob/main/skills/.curated/frontend-skill/SKILL.md
的规范，重新设计 <某页面>。要求：强视觉锚点首屏、减少通用卡片堆叠、
内容承担叙事而不是堆图标。
```

## 单个会话文件长这样

```markdown
---
title: "software protocol issues"
date: 2026-03-20
scope: bridge
phase: 01-scaffold
source: specstory
prompts: 5
---

# software protocol issues

> 来源：`specstory`　·　共 5 条用户提示词。已按照仓库脱敏规则去除路径
> / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

\`\`\`text
@classweave-doc/protocol.md 请问这个软件协议，有什么问题，需要解决。
\`\`\`

## Prompt 2
...
```

## 推荐入门路径

如果你只想快速看几个**有代表性**的提示词，推荐从这几条入手：

1. **「项目从 0 到 1」** — 完整的需求描述模板，约束清晰、不留歧义
   - [`bridge/01-scaffold/2026-03-18-Project-name.md`](bridge/01-scaffold/)
2. **「跨端协议第一性思考」** — 让 AI 反向找出协议中"命名不一致 / 字段歧义"等坑
   - [`bridge/01-scaffold/2026-03-20-software-protocol-issues.md`](bridge/01-scaffold/)
3. **「让 AI 帮你把整套 Bridge 落到代码」** — 详细约束的 PoC 任务书
   - [`bridge/02-protocol/`](bridge/02-protocol/)
4. **「Flutter 多端连接如何分层」** — 客户端会话串
   - [`client/02-protocol/`](client/02-protocol/)
5. **「macOS 端 PowerPoint + 白板叠加层」** — 主控端难点排错
   - [`host/01-scaffold/`](host/01-scaffold/)

## 脱敏说明

抽取脚本会自动替换以下内容（[`tools/extract_prompts.py`](tools/extract_prompts.py) 中的 `SECRET_PATTERNS`）：

| 类别 | 替换为 |
| --- | --- |
| Aliyun AccessKey ID（`LTAI…`）、SecretKey | `<REDACTED_ALIYUN_AK>` / `<REDACTED_ALIYUN_SK>` |
| Apple Developer Team ID | `<REDACTED_APPLE_TEAM_ID>` |
| JWT / OIDC token（`eyJ…`） | `<REDACTED_JWT>` |
| `ACCESS_KEY=…` / `SECRET=…` 形式的环境变量 | `<REDACTED>` |
| 邮箱 | `<email>` |
| 中国手机号 | `<phone>` |
| `/Users/<name>/...` 形式的本地路径 | `~/...` |
| `local.properties` 中的 `sdk.dir` | `<LOCAL_ANDROID_SDK_PATH>` |

如果你在浏览过程中**仍然**发现了任何疑似敏感信息（人名、内部链接、未公开
的成绩 / 评分细节等），欢迎提 PR / Issue，我们会尽快修复。

## 在自己的项目中复用抽取脚本

```bash
python3 tools/extract_prompts.py \
    --claude-dir    ~/.claude/projects \
    --specstory-dir ./.specstory/history \
    --out           . \
    --purge
```

> 本仓库实际生成时还用了两个收紧参数：
>
> ```bash
> --max-date 2026-04-18 \
> --require-cwd-substring classweave
> ```
>
> 前者把更晚的会话（开源化 / 加 git remote / 单条调试日志等噪声较大的
> 内容）整体排除；后者只对 Claude Code 生效，要求会话所在工作目录
> （`cwd`）必须包含 `classweave`，避免本地 Claude Code 客户端串到的其他
> 项目（如曾经的 RoboTask-Proof）会话被误抓进来。

脚本会自动按文件名 / 内容关键词将每个会话归类到 `bridge / client / host /
general` 中的某一个，并按日期落到对应阶段子目录下。如果你的项目结构不同，
直接修改 `OUT_SCOPES` 与 `SCOPE_KEYWORDS` 即可。

脚本中还有一个 `SKIP_RULES` 列表，用于**整段丢弃与产品本体无关的会话**。
本仓库用它过滤了两类内容：

- 原本散落在 `general/03-ui` / `general/04-debug` 下的**官网迭代**会话；
- 原本会被归到 `05-opensource` 的**开源化 / 脱敏 / 加 git 仓库**类元会话。

同样地，若你需要把抽取范围限定在某些模块，往 `SKIP_RULES` 里加一条
`(topic_keywords, context_keywords, anti_keywords)` 三元组即可——前两组都
命中才会丢弃，第三组中任意命中则会**否决丢弃**（用来保护偶然提及该话题
的真正业务会话）。

## 许可证

本仓库以 **Apache License 2.0** 协议开源，详见 [LICENSE](LICENSE)。
若你认为提示词文本更适合 **CC BY 4.0** 等内容许可，欢迎在 Issue 中讨论。

## 相关项目

ClassWeave 由多个独立子项目组成，所有仓库均托管在 GitHub 组织
[@ClassWeave](https://github.com/ClassWeave)：

- **[classweave-prompts](https://github.com/ClassWeave/classweave-prompts)**（本项目）— Vibe coding 提示词与方法论沉淀
- **[classweave-host](https://github.com/ClassWeave/classweave-host)** — macOS 主控端
- **[classweave-client](https://github.com/ClassWeave/classweave-client)** — iOS / Android 学生客户端（Flutter）
- **[classweave-bridge](https://github.com/ClassWeave/classweave-bridge)** — Android 中继桥接（OrangePI）
