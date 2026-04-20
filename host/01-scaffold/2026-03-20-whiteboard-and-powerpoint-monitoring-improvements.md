---
title: "whiteboard and powerpoint monitoring improvements"
date: 2026-03-20
scope: host
phase: 01-scaffold
source: specstory
prompts: 5
---

# whiteboard and powerpoint monitoring improvements

> 来源：`specstory`　·　共 5 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
@classweave-host Please make the following targeted fixes to the current whiteboard and PowerPoint monitoring implementation in ClassWeave Host. Keep the existing architecture as stable as possible, and only refactor where needed to improve behavior and UI consistency.

Requirements:

1. Pen strokes should not auto-close
- The pen/stroke tool should remain an open freehand path.
- Do not automatically close the stroke into a polygon or filled shape.
- Keep the raw path exactly as drawn by the user.

2. Color and size controls should appear above the selected tool
- When a tool is selected, its related color and size/thickness controls should appear above that tool.
- Do not place these controls in the same horizontal row as the main toolbar items.
- The UI should feel like a compact vertical expansion / contextual panel above the active tool.
- This applies to tools such as pen, text, sticky note, shape, and eraser where relevant.

3. Line and arrow shapes should be drawn directly as lines
- In the shape tool, “line” and “arrow” should not be created by dragging out a rectangular bounding box first.
- Instead, they should be drawn directly from start point to end point as a simple line gesture.
- The drag interaction should behave like:
  - mouse down = line start
  - mouse drag = preview line
  - mouse up = line end
- Arrow should use the same interaction, with an arrowhead at the end.

4. Merge whiteboard status, whiteboard controls, and whiteboard canvas into one unified area
- The whiteboard UI should not be split into three separate panels/sections for status, controls, and canvas.
- Merge them into one integrated whiteboard workspace.
- The final layout should feel like a single coherent whiteboard interface, not multiple disconnected boards.
- Keep it clean and suitable for classroom use.

5. Investigate and fix or explain the repeated debug log
- The following debug log keeps repeating in a loop:
  [20:32:12.427] [macOS/host] ppt-slide-state-raw state=slide show state paused
- Please determine why this log is looping continuously.
- If this is unintended, fix the root cause.
- If the loop is expected because of the current PowerPoint monitor polling logic or event source, explain clearly why it happens and reduce unnecessary repeated logging.
- The goal is to avoid noisy repetitive logs while preserving useful state transitions.

Implementation notes:
- Do not break the existing deck mode, danmaku, protocol flow, or whiteboard sync behavior.
- Preserve the current code structure where possible, but improve the UI logic cleanly.
- Use the same visual language and existing Chinese UI style where appropriate.
- Prefer solving state ownership / rendering issues properly rather than adding hacks.

Deliverables:
1. Implement the changes directly in code.
2. Briefly summarize which files were modified.
3. For item 5, clearly explain the root cause of the repeated ppt-slide-state-raw log and what you changed.
4. Mention any remaining edge cases if they still exist.
```

## Prompt 2

```text
Implement the plan as specified, it is attached for your reference. Do NOT edit the plan file itself.

To-do's from the plan have already been created. Do not create them again. Mark them as in_progress as you work, starting with the first one. Don't stop until you have completed all the to-dos.
```

## Prompt 3

```text
'CC_MD5' was deprecated in macOS 10.15: This function is cryptographically broken and should not be used in security contexts. Clients should migrate to SHA256 (or stronger). @classweave-host/ClassWeaveHost/ClassWeaveHost/Services/OSSUploadService.swift:108
```

## Prompt 4

```text
文档也要修改，让其他端也能知道。
```

## Prompt 5

```text
还是有问题，画笔画了会自动闭合，请检查
```
