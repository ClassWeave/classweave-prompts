---
title: "classweavehost project exploration"
date: 2026-03-20
scope: host
phase: 01-scaffold
source: specstory
prompts: 1
---

# classweavehost project exploration

> 来源：`specstory`　·　共 1 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
Thoroughly explore ~/project/MEM/classweave/classweave-host/ to understand what is already implemented and what is missing. I need:

1. Read ALL Swift source files - every single one. The project is at ClassWeaveHost/ClassWeaveHost/
2. What features are already working (MPC, danmaku, PPT monitoring, UI)?
3. What protocol-level features are NOT yet implemented (session management, command dispatching, ack/error, state stores, sync, heartbeat, etc.)?
4. What is the current MPC message format - does it use the unified envelope from protocol.md or a simpler format?
5. What is the current state of the HostViewModel - what does it manage?
6. Are there any TODOs or placeholder code?

Read every .swift file and return a comprehensive summary of implemented vs missing functionality.
```
