---
title: "flutter client project asset exploration"
date: 2026-03-25
scope: client
phase: 02-protocol
source: specstory
prompts: 1
---

# flutter client project asset exploration

> 来源：`specstory`　·　共 1 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
Explore the Flutter client project at ~/project/MEM/classweave/classweave-client to understand:

1. How the app launcher icon is currently configured - check pubspec.yaml for flutter_launcher_icons or similar config, check android/app/src/main/res/ for existing icons, check ios/Runner/Assets.xcassets/AppIcon.appiconset/
2. Where the current "cw logo" is used on the homepage - search for references to "cw", "logo", "classweave" in dart files under lib/ui/, especially in any home/main/shell pages
3. Check the assets folder structure - look at lib/ui/shared/ and any assets/ directories
4. Check the current wb_toolbar.dart file at lib/ui/shared/wb_toolbar.dart for any logo references

Be thorough - search for image asset references, logo widgets, and icon configurations. Return:
- The current launcher icon setup (pubspec.yaml config, asset paths)
- Where and how the current logo/icon is used in the homepage code (file paths, line numbers, widget code)
- The assets directory structure
```
