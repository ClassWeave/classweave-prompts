---
title: "flutter client project exploration"
date: 2026-03-26
scope: client
phase: 02-protocol
source: specstory
prompts: 1
---

# flutter client project exploration

> 来源：`specstory`　·　共 1 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
Explore the Android native side of the Flutter client project. I need to understand:

1. Check ~/project/MEM/classweave/classweave-client/android/ for:
   - android/app/src/main/AndroidManifest.xml
   - android/app/build.gradle or build.gradle.kts
   - Any existing Kotlin/Java source files in android/app/src/main/java/ or android/app/src/main/kotlin/
   - The package name being used

2. Check ~/project/MEM/classweave/classweave-client/ios/ for:
   - Any MPC-related Swift files (to understand the pattern used for method channels)

3. Check if there's a pubspec.yaml with any nearby_connections or similar Flutter plugins already listed

4. Check ~/project/MEM/classweave/classweave-client/lib/core/protocol/envelope_codec.dart for the encoding/decoding logic

Return FULL content of all found files.
```
