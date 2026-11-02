---
title: "bpy.ops.mesh.select_axis"
date: 2026-10-17
tags: [blender-operators, official-reference, imported-metadata]
evidence: imported-unreviewed
implementation: false
tested_operator_call: false
tested_poll: false
blender_version: "4.4.3"
build_hash: "802179c51ccc"
license: "GPL-3.0-or-later; upstream notices retained"
---

# bpy.ops.mesh.select_axis

Related: [mesh namespace](../../Namespaces/mesh.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Select all data in the mesh on a single axis

| Identity | Captured value |
| --- | --- |
| RNA identifier | `MESH_OT_select_axis` |
| Display name | Select Axis |
| RNA base | `OperatorProperties` |
| Keyword-property records | 4 |

## Parameters

### `orientation` — ENUM

Axis orientation

| Metadata | Value |
| --- | --- |
| `name` | "Axis Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "LOCAL" |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `GLOBAL` | Global | 0 | Align the transformation axes to world space |
| `LOCAL` | Local | 1 | Align the transformation axes to the selected objects' local space |
| `NORMAL` | Normal | 2 | Align the transformation axes to average normal of selected elements (bone Y axis for pose mode) |
| `GIMBAL` | Gimbal | 4 | Align each axis to the Euler rotation axis as used for input |
| `VIEW` | View | 3 | Align the transformation axes to the window |
| `CURSOR` | Cursor | 5 | Align the transformation axes to the 3D cursor |
| `PARENT` | Parent | 6 | Align the transformation axes to the object's parent space |

### `sign` — ENUM

Side to select

| Metadata | Value |
| --- | --- |
| `name` | "Axis Sign" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "POS" |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `POS` | Positive Axis | 0 |  |
| `NEG` | Negative Axis | 1 |  |
| `ALIGN` | Aligned Axis | 2 |  |

### `axis` — ENUM

Select the axis to compare each vertex on

| Metadata | Value |
| --- | --- |
| `name` | "Axis" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "X" |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `X` | X | 0 |  |
| `Y` | Y | 1 |  |
| `Z` | Z | 2 |  |

### `threshold` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Threshold" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 9.999999747378752e-05 |
| `hard_min` | 9.999999974752427e-07 |
| `hard_max` | 50.0 |
| `soft_min` | 9.999999747378752e-06 |
| `soft_max` | 10.0 |
| `step` | 1.0 |
| `precision` | 3 |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false,
  "is_array": false
}
```

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.mesh.html#bpy.ops.mesh.select_axis). Individual endpoint not verified.
