---
title: BillboardGui.Size — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BillboardGui/properties/BillboardGui.Size
owner: BillboardGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BillboardGui.yaml
source_sha256: 290164a76e3434042cf921e23f1f54b7b0a82de4a085dee7734408e363e33d16
member_sha256: 1bbec38228ab4b461c5ed9da9bc8e5b71a64dee9ea26291d5773b612a5a68dbd
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BillboardGui.Size — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#billboardgui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
BillboardGui.Size: UDim2
```

Controls the size that the [BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) will have on screen.

Controls the size that the [BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) will have on screen.
Unlike [GuiObject.Size](../GuiObject/Size%20-%20property.md), the
[scale](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/position-and-size.md) components of this property
set the billboard's stud size in 3D space.

**Type:** `UDim2` — [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BillboardGui#Size) · [Exact member record](../../../Records/Members/2e5f660306a3af22b961.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
