---
title: TextChatMessage.ChatWindowMessageProperties — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextChatMessage/properties/TextChatMessage.ChatWindowMessageProperties
owner: TextChatMessage
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextChatMessage.yaml
source_sha256: faf376f16a815667609e3c8d8e299185555fe62866232d6656c8a396e65ed081
member_sha256: 1ee0b612ed080bef3ea4707694f4c0977fa744095a82f73268133210d0cf4cee
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatMessage.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextChatMessage.ChatWindowMessageProperties — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textchatmessage) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextChatMessage.ChatWindowMessageProperties: ChatWindowMessageProperties
```

A reference to the [ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md) that overrides the
appearance of this message in the chat window.

A reference to the [ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md) instance that
overrides [ChatWindowConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowConfiguration.md) properties for this individual
message as displayed in the chat window.

This property is `nil` by default. It is populated when your
[TextChatService.OnChatWindowAdded](../TextChatService/OnChatWindowAdded%20-%20callback.md) callback returns a
[ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md) instance, typically created with
[ChatWindowConfiguration:DeriveNewMessageProperties()](../ChatWindowConfiguration/DeriveNewMessageProperties%20-%20method.md): the returned
instance is stored here on the resulting [TextChatMessage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md). Any
properties set on it take precedence over the shared
[ChatWindowConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowConfiguration.md) when the message is rendered.

**Type:** `ChatWindowMessageProperties` — [ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Chat"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatMessage.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextChatMessage#ChatWindowMessageProperties) · [Exact member record](../../../Records/Members/bd39271fd67b01250eda.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
