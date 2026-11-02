---
title: TextChatService.OnChatWindowAdded — callback
tags:
- roblox-symbol
- imported-reference
- callback
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextChatService/callbacks/TextChatService.OnChatWindowAdded
owner: TextChatService
namespace: classes
kind: callbacks
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextChatService.yaml
source_sha256: 303df4257784e0036ff24b2676c8f9e6e34e9084a995182c6daaa95212d50120
member_sha256: 77be915927375b869e1c605c878074a2f64a68f709b1f2eed1a0fa8ca1dbb809
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextChatService.OnChatWindowAdded — callback

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textchatservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextChatService.OnChatWindowAdded(message: TextChatMessage) -> Tuple
```

Called when a new message is about to be displayed in the chat window.
This can only be implemented on the client.

Called when a new message is about to be displayed in the chat window.
This can only be implemented on the client.

Use this to customize individual messages that appear in the chat window.
If this callback returns a [ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md), those
properties will be applied to the associated message, overriding
[ChatWindowConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowConfiguration.md) properties. If a [UIGradient](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGradient.md) is
parented under [ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md), it will also override
the [TextColor3](../ChatWindowConfiguration/TextColor3%20-%20property.md) property defined
in [ChatWindowConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowConfiguration.md).

When bound to the client sending a message, this callback is run twice:
first when the message is initially sent and received locally, then again
when the client receives the result of the filtered message from the
server.

### Parameters

**message** — `TextChatMessage` — [TextChatMessage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The incoming [TextChatMessage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md).

### Returns

**Result 1** — `Tuple`

If a [ChatWindowMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md) is returned, its properties
override the [ChatWindowConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowConfiguration.md) properties.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Chat"
  ],
  "writeCapabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextChatService#OnChatWindowAdded) · [Exact member record](../../../Records/Members/f836bb00c494602954a4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
