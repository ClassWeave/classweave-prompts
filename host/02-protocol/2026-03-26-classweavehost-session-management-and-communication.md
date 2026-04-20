---
title: "classweavehost session management and communication"
date: 2026-03-26
scope: host
phase: 02-protocol
source: specstory
prompts: 1
---

# classweavehost session management and communication

> 来源：`specstory`　·　共 1 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
Read the following files in ~/project/MEM/classweave/classweave-host/ClassWeaveHost/ClassWeaveHost/ and return their full contents:

1. Session/SessionManager.swift
2. Services/CommandDispatcher.swift
3. Session/ClientRegistry.swift
4. Services/OutboundRouter.swift

I need to see how the Host handles:
- session.hello from the Bridge (role=bridge)
- How it registers Bridge clients
- How it sends session.welcome back
- How the OutboundRouter sends to USB

Return the FULL file contents for each file.
```
