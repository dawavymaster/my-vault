---
title: "bpy.ops.mesh.dissolve_limited"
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

# bpy.ops.mesh.dissolve_limited

Related: [mesh namespace](../../Namespaces/mesh.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Dissolve selected edges and vertices, limited by the angle of surrounding geometry

| Identity | Captured value |
| --- | --- |
| RNA identifier | `MESH_OT_dissolve_limited` |
| Display name | Limited Dissolve |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `angle_limit` — FLOAT

Angle limit

| Metadata | Value |
| --- | --- |
| `name` | "Max Angle" |
| `subtype` | "ANGLE" |
| `unit` | "ROTATION" |
| `default` | 0.0872664600610733 |
| `hard_min` | 0.0 |
| `hard_max` | 3.1415927410125732 |
| `soft_min` | 0.0 |
| `soft_max` | 3.1415927410125732 |
| `step` | 10.0 |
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

### `use_dissolve_boundaries` — BOOLEAN

Dissolve all vertices in between face boundaries

| Metadata | Value |
| --- | --- |
| `name` | "All Boundaries" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | false |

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

### `delimit` — ENUM

Delimit dissolve operation

| Metadata | Value |
| --- | --- |
| `name` | "Delimit" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_flag` | ["NORMAL"] |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": true,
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
| `NORMAL` | Normal | 1 | Delimit by face directions |
| `MATERIAL` | Material | 2 | Delimit by face material |
| `SEAM` | Seam | 4 | Delimit by edge seams |
| `SHARP` | Sharp | 8 | Delimit by sharp edges |
| `UV` | UVs | 16 | Delimit by UV coordinates |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.mesh.html#bpy.ops.mesh.dissolve_limited). Individual endpoint not verified.
