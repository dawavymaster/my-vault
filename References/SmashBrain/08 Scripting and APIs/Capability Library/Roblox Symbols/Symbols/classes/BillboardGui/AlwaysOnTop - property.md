---
title: BillboardGui.AlwaysOnTop — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BillboardGui/properties/BillboardGui.AlwaysOnTop
owner: BillboardGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BillboardGui.yaml
source_sha256: 290164a76e3434042cf921e23f1f54b7b0a82de4a085dee7734408e363e33d16
member_sha256: 36e9b8ea4f62807e3d35461febd4193af8ccf2185f012e56e4c4b55a616a8116
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BillboardGui.AlwaysOnTop — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#billboardgui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
BillboardGui.AlwaysOnTop: boolean
```

Determines whether the [BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) will always be rendered on top
of other 3D objects.

This property determines whether the [BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) will always
render on top of other 3D objects.

When set to `false` (default), the [BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) renders like other
3D content and is occluded by other 3D objects. When set to `true`, the
[BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) always renders on top of 3D content and the
appearance changes significantly:

- Colors match how they appear inside a [ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md).
- Text may appear sharper on high DPI devices.
- [LightInfluence](LightInfluence%20-%20property.md) is treated as though
  it's `0`.
- [Brightness](Brightness%20-%20property.md) has no effect.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BillboardGui#AlwaysOnTop) · [Exact member record](../../../Records/Members/f0353aeebd592a36912e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
