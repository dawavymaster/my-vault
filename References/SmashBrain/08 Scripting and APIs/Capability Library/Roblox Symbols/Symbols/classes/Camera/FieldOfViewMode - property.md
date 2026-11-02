---
title: Camera.FieldOfViewMode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Camera/properties/Camera.FieldOfViewMode
owner: Camera
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Camera.yaml
source_sha256: 2a0c038e5cb21dbc34610adc5be64bbe604e8222a83edf2cc2b2b08c779c0ee6
member_sha256: 0c056036aa13517223eacdfe3b696280fa3d2540cdc9d274aa5e8d8c6b980ab5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Camera.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Camera.FieldOfViewMode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#camera) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotReplicated"]`.

Owner declared inheritance: [PVInstance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVInstance.md).

### Declaration

```text
Camera.FieldOfViewMode: FieldOfViewMode
```

Determines the FOV value of the [Camera](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md) that's invariant under
viewport size changes.

The camera's [FieldOfView](FieldOfView%20-%20property.md) (FOV) must be updated
to reflect [ViewportSize](ViewportSize%20-%20property.md) changes. The value of
`FieldOfViewMode` determines which FOV value will be kept constant.

For example, when this property is set to [FieldOfViewMode.Vertical](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FieldOfViewMode.md),
the horizontal FOV is updated when the viewport is resized, but the
vertical FOV is kept constant. If this property is set to
[FieldOfViewMode.Diagonal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FieldOfViewMode.md), both horizontal and vertical FOV might be
changed to keep the diagonal FOV constant.

**Type:** `FieldOfViewMode` — [FieldOfViewMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FieldOfViewMode.md)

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
  "category": "Camera",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Camera.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Camera#FieldOfViewMode) · [Exact member record](../../../Records/Members/4091613ad3365e62dd3f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
