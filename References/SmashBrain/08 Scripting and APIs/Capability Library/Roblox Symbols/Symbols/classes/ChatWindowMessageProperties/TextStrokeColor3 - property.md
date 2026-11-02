---
title: ChatWindowMessageProperties.TextStrokeColor3 — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ChatWindowMessageProperties/properties/ChatWindowMessageProperties.TextStrokeColor3
owner: ChatWindowMessageProperties
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ChatWindowMessageProperties.yaml
source_sha256: dfbacade7e70385493b677bda7ba93f85e5762d0a2029c9c326a5b6005b9cab0
member_sha256: 43b69e308474d1f481e0c17f2f2f1deae87f78cf7d7dd8197d45aba5d0967601
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowMessageProperties.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ChatWindowMessageProperties.TextStrokeColor3 — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowMessageProperties.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#chatwindowmessageproperties) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [TextChatMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessageProperties.md).

### Declaration

```text
ChatWindowMessageProperties.TextStrokeColor3: Color3
```

Stroke color applied to text in the chat window.

Determines the stroke color applied to text in the chat window. Default
value is [Color3.fromRGB(0, 0, 0)](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) (black).

**Type:** `Color3` — [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md)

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
  "category": "Appearance",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowMessageProperties.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ChatWindowMessageProperties#TextStrokeColor3) · [Exact member record](../../../Records/Members/609eed4584c0fe13e3e9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
