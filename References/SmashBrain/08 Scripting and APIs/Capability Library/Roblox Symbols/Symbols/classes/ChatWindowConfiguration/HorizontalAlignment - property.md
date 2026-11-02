---
title: ChatWindowConfiguration.HorizontalAlignment — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ChatWindowConfiguration/properties/ChatWindowConfiguration.HorizontalAlignment
owner: ChatWindowConfiguration
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ChatWindowConfiguration.yaml
source_sha256: 24cc272ba7e6957b324aa8dca45986061c36b3f247b5becfb85147157548f153
member_sha256: 102c2b809259d6a422dbc6dd7f845f78f8b13e44e27295359cd8d999e4d38488
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowConfiguration.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ChatWindowConfiguration.HorizontalAlignment — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatWindowConfiguration.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#chatwindowconfiguration) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [TextChatConfigurations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatConfigurations.md).

### Declaration

```text
ChatWindowConfiguration.HorizontalAlignment: HorizontalAlignment
```

Horizontal alignment of the chat window.

Horizontal alignment of the chat window. Behaves similarly to
[UIGridStyleLayout.HorizontalAlignment](../UIGridStyleLayout/HorizontalAlignment%20-%20property.md). Setting to
[Left](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HorizontalAlignment.md) or [Right](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HorizontalAlignment.md) adding
a small padding away from touching the corresponding horizontal edge of
the screen. Setting to [Center](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HorizontalAlignment.md) aligns the window
in the horizontal middle of the screen. Default value is
[Left](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HorizontalAlignment.md).

**Type:** `HorizontalAlignment` — [HorizontalAlignment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HorizontalAlignment.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "Unsafe",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatWindowConfiguration.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ChatWindowConfiguration#HorizontalAlignment) · [Exact member record](../../../Records/Members/21ed0424a4aedf5bb650.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
