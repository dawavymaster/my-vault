---
title: ChatWindowConfiguration:DeriveNewMessageProperties — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ChatWindowConfiguration/methods/ChatWindowConfiguration:DeriveNewMessageProperties
owner: ChatWindowConfiguration
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ChatWindowConfiguration.yaml
source_sha256: 24cc272ba7e6957b324aa8dca45986061c36b3f247b5becfb85147157548f153
member_sha256: 97cbe37b2a5f0834e8267d5654051721823d9742f367eb166501ed6053ece242
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowConfiguration.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ChatWindowConfiguration:DeriveNewMessageProperties — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowConfiguration.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#chatwindowconfiguration) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [TextChatConfigurations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatConfigurations.md).

### Declaration

```text
ChatWindowConfiguration:DeriveNewMessageProperties() -> ChatWindowMessageProperties
```

Creates a new [ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md) instance that can be
used to customize the appearance of messages in the chat window.

Creates a new [ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md) instance that can be
used to customize the appearance of messages in the chat window.
[ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md) inherits from
[TextChatMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessageProperties.md).

This is intended to be used during custom
[TextChatService.OnChatWindowAdded](../TextChatService/OnChatWindowAdded%20-%20callback.md) callbacks.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `ChatWindowMessageProperties` — [ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md)

A new [ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md) instance whose values you
can modify and return from a [TextChatService.OnChatWindowAdded](../TextChatService/OnChatWindowAdded%20-%20callback.md)
callback to customize how individual messages appear in the chat
window.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Chat"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "TextChatService-User-Chat",
  "ChatWindowConfiguration-DeriveNewMessageProperties"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowConfiguration.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ChatWindowConfiguration#DeriveNewMessageProperties) · [Exact member record](../../../Records/Members/550e09b4c9fe0a632be1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
