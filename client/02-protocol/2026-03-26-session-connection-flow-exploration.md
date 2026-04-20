---
title: "session connection flow exploration"
date: 2026-03-26
scope: client
phase: 02-protocol
source: specstory
prompts: 1
---

# session connection flow exploration

> 来源：`specstory`　·　共 1 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
Explore the session connection flow in ~/project/MEM/classweave/classweave-client/lib/. I need to understand:

1. How session_provider.dart handles transport selection and connection
2. How the pairing screen works - discovery, peer selection, connection
3. How platform detection works (iOS vs Android)
4. The MessageFactory and how messages are serialized
5. The CommandEmitter and how messages are sent
6. Any platform-specific code or method channels

Check these files thoroughly:
- lib/features/session/session_provider.dart (FULL content)
- lib/ui/pairing/pairing_screen.dart (FULL content) 
- lib/app/ directory (all files)
- lib/core/services/command_emitter.dart
- lib/core/protocol/envelope.dart

Return the FULL content of each file.
```
