---
title: BillboardGui.Active — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BillboardGui/properties/BillboardGui.Active
owner: BillboardGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BillboardGui.yaml
source_sha256: 290164a76e3434042cf921e23f1f54b7b0a82de4a085dee7734408e363e33d16
member_sha256: a9b9f95e53ce2000f50dec6f4fe4cdd2a4318b84e724dc68a4551e6577b6a54d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BillboardGui.Active — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#billboardgui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
BillboardGui.Active: boolean
```

Controls whether the descendants will receive input events.

Controls whether the descendants will receive input events. If the
[BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) contains a [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md), that button will become
clickable only if [Active](Active%20-%20property.md) is set to `true` on
both the [BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) **and** the button.

Note that interactive UI elements like [ImageButtons](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageButton.md)
and [TextButtons](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md) inside a [BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) will only
receive user input if they are parented to the [PlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerGui.md),
typically via placing the [BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) inside [StarterGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterGui.md).
The [Adornee](Adornee%20-%20property.md) property can be used to target a
part or attachment in the 3D world while the [BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) itself
remains in the [PlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerGui.md).

**Type:** `boolean`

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BillboardGui#Active) · [Exact member record](../../../Records/Members/708d52121ed733c829c6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
