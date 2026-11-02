---
title: "bpy.ops.mesh.select_similar"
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

# bpy.ops.mesh.select_similar

Related: [mesh namespace](../../Namespaces/mesh.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Select similar vertices, edges or faces by property types

| Identity | Captured value |
| --- | --- |
| RNA identifier | `MESH_OT_select_similar` |
| Display name | Select Similar |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "VERT_NORMAL" |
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
| `VERT_NORMAL` | Normal | 0 |  |
| `VERT_FACES` | Amount of Adjacent Faces | 1 |  |
| `VERT_GROUPS` | Vertex Groups | 2 |  |
| `VERT_EDGES` | Amount of Connecting Edges | 3 |  |
| `VERT_CREASE` | Vertex Crease | 4 |  |
| `EDGE_LENGTH` | Length | 101 |  |
| `EDGE_DIR` | Direction | 102 |  |
| `EDGE_FACES` | Amount of Faces Around an Edge | 103 |  |
| `EDGE_FACE_ANGLE` | Face Angles | 104 |  |
| `EDGE_CREASE` | Crease | 105 |  |
| `EDGE_BEVEL` | Bevel | 106 |  |
| `EDGE_SEAM` | Seam | 107 |  |
| `EDGE_SHARP` | Sharpness | 108 |  |
| `EDGE_FREESTYLE` | Freestyle Edge Marks | 109 |  |
| `FACE_MATERIAL` | Material | 201 |  |
| `FACE_AREA` | Area | 202 |  |
| `FACE_SIDES` | Polygon Sides | 203 |  |
| `FACE_PERIMETER` | Perimeter | 204 |  |
| `FACE_NORMAL` | Normal | 205 |  |
| `FACE_COPLANAR` | Coplanar | 206 |  |
| `FACE_SMOOTH` | Flat/Smooth | 207 |  |
| `FACE_FREESTYLE` | Freestyle Face Marks | 208 |  |

### `compare` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Compare" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "EQUAL" |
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
| `EQUAL` | Equal | 0 |  |
| `GREATER` | Greater | 1 |  |
| `LESS` | Less | 2 |  |

### `threshold` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Threshold" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.0 |
| `hard_min` | 0.0 |
| `hard_max` | 100000.0 |
| `soft_min` | 0.0 |
| `soft_max` | 1.0 |
| `step` | 0.009999999776482582 |
| `precision` | 5 |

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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.mesh.html#bpy.ops.mesh.select_similar). Individual endpoint not verified.
