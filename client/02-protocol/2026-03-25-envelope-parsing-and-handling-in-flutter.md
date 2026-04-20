---
title: "envelope parsing and handling in flutter"
date: 2026-03-25
scope: client
phase: 02-protocol
source: specstory
prompts: 1
---

# envelope parsing and handling in flutter

> 来源：`specstory`　·　共 1 条用户提示词。 已按照仓库脱敏规则去除路径 / 凭据 / 邮箱 / 手机号等敏感信息。

## Prompt 1

```text
In the Flutter/Dart project at ~/project/MEM/classweave/classweave-client, search for all code related to:

1. **Envelope parsing/decoding**: How does the client decode incoming envelopes? Find EnvelopeCodec, Envelope.fromJson, or similar. Search for "decode", "fromJson", "EnvelopeCodec", "parse" in the protocol directory.

2. **The "kind" field handling**: How does the client interpret the "kind" field of envelopes? What values does it expect? Search for "Kind", "kind", "stateFull", "state.full", "stateDelta", "state.delta".

3. **Domain and action constants**: What are the exact string values for domains and actions? Read the domains.dart and actions.dart files completely.

4. **Any error handling or debug logging**: Where might parsing errors be caught/logged? Look for try/catch blocks around envelope decoding.

Return all relevant file paths and full file contents for the envelope codec, envelope model, domains, actions, and kind constants.
```
