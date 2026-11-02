---
title: "bpy.ops.mesh.symmetrize"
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

# bpy.ops.mesh.symmetrize

Related: [mesh namespace](../../Namespaces/mesh.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Enforce symmetry (both form and topological) across an axis

| Identity | Captured value |
| --- | --- |
| RNA identifier | `MESH_OT_symmetrize` |
| Display name | Symmetrize |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `direction` — ENUM

Which sides to copy from and to

| Metadata | Value |
| --- | --- |
| `name` | "Direction" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NEGATIVE_X" |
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
| `NEGATIVE_X` | -X to +X | 0 |  |
| `POSITIVE_X` | +X to -X | 3 |  |
| `NEGATIVE_Y` | -Y to +Y | 1 |  |
| `POSITIVE_Y` | +Y to -Y | 4 |  |
| `NEGATIVE_Z` | -Z to +Z | 2 |  |
| `POSITIVE_Z` | +Z to -Z | 5 |  |

### `threshold` — FLOAT

Limit for snap middle vertices to the axis center

| Metadata | Value |
| --- | --- |
| `name` | "Threshold" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 9.999999747378752e-05 |
| `hard_min` | 0.0 |
| `hard_max` | 10.0 |
| `soft_min` | 9.999999747378752e-06 |
| `soft_max` | 0.10000000149011612 |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.mesh.html#bpy.ops.mesh.symmetrize). Individual endpoint not verified.
