---
title: "classweave documentation search"
date: 2026-03-20
scope: host
phase: 01-scaffold
source: specstory
prompts: 1
---

# classweave documentation search

> 来源：`specstory`　·　共 1 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
Search the classweave project at ~/project/MEM/classweave/ for documentation files that describe the protocol, architecture, data models, or whiteboard/shape specification. Look for:
1. Any markdown files (.md) that document the protocol, message format, or whiteboard element schema
2. Any docs that describe shape types (line, arrow, rect, ellipse) and their coordinate format (x, y, w, h)
3. Any architecture documentation that other clients (iOS, Android) would reference

Search broadly across the entire classweave workspace, not just classweave-host. Check directories like classweave-docs, docs, protocol, etc.

Return the full file paths and the relevant sections that discuss whiteboard element schema, shape coordinates, or anything that would need updating when changing how line/arrow shapes store their coordinates.
```
