---
title: "whiteboard events implementation in swift"
date: 2026-03-25
scope: host
phase: 02-protocol
source: specstory
prompts: 1
---

# whiteboard events implementation in swift

> 来源：`specstory`　·　共 1 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
In the Swift project at ~/project/MEM/classweave/classweave-host, search for all code related to whiteboard events being sent to clients. Look for:

1. **Whiteboard state broadcasting**: How does the Host send whiteboard state (full/delta) to clients? Search for "wb", "whiteboard", "stroke", "strokeCommitted", "state.full", "state.delta", "stateFull", "stateDelta".

2. **Envelope/message construction**: How are whiteboard messages constructed and encoded? Search for "Envelope", "EnvelopeCodec", "encode", "kind", "domain", "action" in the context of whiteboard.

3. **The protocol format**: How does the Host encode the "kind" field - as a string like "state.full" or differently? Compare with the client's expected format.

Return all relevant file paths and key code snippets showing how whiteboard events are constructed and sent.
```
