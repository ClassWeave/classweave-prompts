---
title: "explore the classweave project"
date: 2026-03-26
scope: bridge
phase: 02-protocol
source: specstory
prompts: 1
---

# explore the classweave project

> 来源：`specstory`　·　共 1 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
Explore the ClassWeave project at ~/project/MEM/classweave to understand:

1. **Bridge side (Kotlin Android)**:
   - Read ~/project/MEM/classweave/classweave-bridge/app/src/main/java/com/classweave/bridge/nearby/NearbyHub.kt - understand the interface (NearbyHubState, NearbyEvent, public methods)
   - Read ~/project/MEM/classweave/classweave-bridge/app/src/main/java/com/classweave/bridge/ui/MainScreen.kt - understand how NearbyHub is used in the ViewModel and UI
   - Read ~/project/MEM/classweave/classweave-bridge/app/src/main/java/com/classweave/bridge/nearby/NearbyCapabilityChecker.kt - understand capability checking
   - Look at the protocol files to understand Envelope: search for EnvelopeCodec, Envelope class definitions in the bridge project

2. **Client side (Flutter)**:
   - Read ~/project/MEM/classweave/classweave-client/android/app/src/main/kotlin/report/mem/mi/classweave_client/NearbyClientPlugin.kt - understand the Flutter plugin interface
   - Read ~/project/MEM/classweave/classweave-client/android/app/src/main/kotlin/report/mem/mi/classweave_client/MainActivity.kt
   - Search for Dart files that use the NearbyClientPlugin method channel (likely in lib/ folder)

3. **Protocol**: 
   - Read ~/project/MEM/classweave/classweave-bridge/app/src/main/java/com/classweave/bridge/protocol/ files to understand Envelope format

Return the FULL contents of:
- NearbyHub.kt (complete)
- MainScreen.kt (complete)
- NearbyCapabilityChecker.kt (complete)
- NearbyClientPlugin.kt (complete)
- MainActivity.kt (complete)
- Any Dart file that calls the nearby method channel
- All protocol files (Envelope, EnvelopeCodec)
- The model files (AppLog, LogLevel)

This is critical - I need the COMPLETE file contents to implement replacement classes.
```
