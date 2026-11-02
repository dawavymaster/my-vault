---
title: SurfaceGui.AlwaysOnTop — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SurfaceGui/properties/SurfaceGui.AlwaysOnTop
owner: SurfaceGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SurfaceGui.yaml
source_sha256: f81867f935a2f332b8688372ff6e6217ba85bd025c5b0868bd4072e7de2a7d6e
member_sha256: d663d2e535402e09cdd3261e6c3248d7c00a1089f42af6326786369a230dd683
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SurfaceGui.AlwaysOnTop — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SurfaceGui.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#surfacegui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SurfaceGuiBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SurfaceGuiBase.md).

### Declaration

```text
SurfaceGui.AlwaysOnTop: boolean
```

Determines whether the [SurfaceGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SurfaceGui.md) will always be rendered on top
of other 3D objects.

This property determines whether the [SurfaceGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SurfaceGui.md) will always render
on top of other 3D objects.

When set to `false` (default), the [SurfaceGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SurfaceGui.md) renders like other
3D content and is occluded by other 3D objects. When set to `true`, the
[SurfaceGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SurfaceGui.md) always renders on top of 3D content and the appearance
changes significantly:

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SurfaceGui#AlwaysOnTop) · [Exact member record](../../../Records/Members/d07b07b3a10736565842.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
