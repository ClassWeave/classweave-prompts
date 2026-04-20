---
title: "bridge android app exploration"
date: 2026-03-26
scope: bridge
phase: 02-protocol
source: specstory
prompts: 1
---

# bridge android app exploration

> 来源：`specstory`　·　共 1 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
Very thoroughly explore the Bridge Android app in ~/project/MEM/classweave/classweave-bridge/. I need to understand:

1. How the bridge handles Nearby Connections (advertising, accepting connections)
2. How messages are forwarded between USB (host) and Nearby (Android clients)
3. The NearbyHub or similar class that manages Android client connections
4. What service type / strategy is used for Nearby Connections
5. The message forwarding logic
6. Any protocol/envelope handling

Read ALL relevant source files in the bridge project, especially:
- Any Nearby Connections related files
- The forwarder/relay logic
- USB transport client
- Main activity/screen
- AndroidManifest.xml for permissions and service declarations

Return the FULL content of each key file.
```
