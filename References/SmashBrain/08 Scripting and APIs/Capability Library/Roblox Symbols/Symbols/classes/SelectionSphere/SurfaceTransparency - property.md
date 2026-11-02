---
title: SelectionSphere.SurfaceTransparency — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SelectionSphere/properties/SelectionSphere.SurfaceTransparency
owner: SelectionSphere
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SelectionSphere.yaml
source_sha256: f3914ffed5dfd53b3af770b6e73cb7c7a0939fa7a79c6345f5f2a0ca8ec1cf24
member_sha256: 87f152afaf1e35c985d6f1a7c9881c09534de7acd5341dc89362bd5acf776fa1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionSphere.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SelectionSphere.SurfaceTransparency — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SelectionSphere.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#selectionsphere) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [PVAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVAdornment.md).

### Declaration

```text
SelectionSphere.SurfaceTransparency: float
```

Determines the transparency of the sphere's surface.

`SurfaceTransparency` determines the transparency of the sphere's surface,
similar to the way [BasePart.Transparency](../BasePart/Transparency%20-%20property.md) works. By default, this
property is `1` which causes the surfaces to be invisible.

See also [Transparency](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SelectionSphere.md), a property of
the superclass [GuiBase3d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase3d.md) which controls the transparency of the
outline rather than the surface.

**Type:** `float`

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
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic",
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionSphere.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SelectionSphere#SurfaceTransparency) · [Exact member record](../../../Records/Members/385b1dc8d8ddc1b3e469.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
