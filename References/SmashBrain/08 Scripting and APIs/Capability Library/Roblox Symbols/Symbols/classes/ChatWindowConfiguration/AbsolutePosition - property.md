---
title: ChatWindowConfiguration.AbsolutePosition — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ChatWindowConfiguration/properties/ChatWindowConfiguration.AbsolutePosition
owner: ChatWindowConfiguration
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ChatWindowConfiguration.yaml
source_sha256: 24cc272ba7e6957b324aa8dca45986061c36b3f247b5becfb85147157548f153
member_sha256: 9e9cbcdf515effba493463fbb03530275e25a21226673039b9f55225c9179fe8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowConfiguration.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ChatWindowConfiguration.AbsolutePosition — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowConfiguration.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#chatwindowconfiguration) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [TextChatConfigurations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatConfigurations.md).

### Declaration

```text
ChatWindowConfiguration.AbsolutePosition: Vector2
```

Actual screen position of the default chat window, in pixels.

Read-only property that provides the screen position of the default chat
window (message list) in pixels. Behaves similarly to
[GuiBase2d.AbsolutePosition](../GuiBase2d/AbsolutePosition%20-%20property.md).

This value represents only the message list portion of the chat UI, not
the entire chat interface. To get the total bounds including the input
bar, see [ChatInputBarConfiguration.AbsolutePosition](../ChatInputBarConfiguration/AbsolutePosition%20-%20property.md) and combine
both regions. See the code example in the class description above.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowConfiguration.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ChatWindowConfiguration#AbsolutePosition) · [Exact member record](../../../Records/Members/6fd0569d5c39204e133e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
