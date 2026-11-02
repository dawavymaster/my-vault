---
title: ChatInputBarConfiguration.AbsolutePosition — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ChatInputBarConfiguration/properties/ChatInputBarConfiguration.AbsolutePosition
owner: ChatInputBarConfiguration
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ChatInputBarConfiguration.yaml
source_sha256: 4f2b71f80be5509add972889c2e454da810fa526d131bc5d9c4da1a6f616ede2
member_sha256: d266081021af249132bceaaddce842281ca3d77d36996478cf15b31104411867
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatInputBarConfiguration.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ChatInputBarConfiguration.AbsolutePosition — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatInputBarConfiguration.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#chatinputbarconfiguration) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [TextChatConfigurations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatConfigurations.md).

### Declaration

```text
ChatInputBarConfiguration.AbsolutePosition: Vector2
```

Actual screen position of the default chat input bar in pixels.

Read-only property that provides the screen position of the default chat
input bar in pixels. Behaves similarly to
[GuiBase2d.AbsolutePosition](../GuiBase2d/AbsolutePosition%20-%20property.md).

This value represents only the input bar portion of the chat UI, not the
entire chat interface. To get the total bounds including the message list,
see [ChatWindowConfiguration.AbsolutePosition](../ChatWindowConfiguration/AbsolutePosition%20-%20property.md) and combine both
regions.

**Type:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "Unsafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Chat"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatInputBarConfiguration.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ChatInputBarConfiguration#AbsolutePosition) · [Exact member record](../../../Records/Members/b84d942291f903958d2c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
