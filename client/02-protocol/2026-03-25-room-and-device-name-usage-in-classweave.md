---
title: "room and device name usage in classweave"
date: 2026-03-25
scope: client
phase: 02-protocol
source: specstory
prompts: 1
---

# room and device name usage in classweave

> 来源：`specstory`　·　共 1 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
Explore the classweave codebase to understand how room names and device names are used during the joining/discovery process. Specifically:

1. How is the Bonjour/mDNS service advertised on the host side (Swift)? What name is used?
2. How does the client (Dart/Flutter) discover and display the service name when joining?
3. Is there a concept of "room name" vs "device name"? Where are they defined and used?

Look in both:
- ~/project/MEM/classweave/classweave-host/ (Swift host app)
- ~/project/MEM/classweave/classweave-client/ (Dart/Flutter client app)

Return:
- The specific files and line numbers where the service/room name is set on the host
- The specific files and line numbers where the name is displayed on the client
- How the name flows from host advertisement to client display
```
