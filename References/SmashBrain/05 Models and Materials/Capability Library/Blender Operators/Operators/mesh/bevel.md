---
title: "bpy.ops.mesh.bevel"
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

# bpy.ops.mesh.bevel

Related: [mesh namespace](../../Namespaces/mesh.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Cut into selected items at an angle to create bevel or chamfer

| Identity | Captured value |
| --- | --- |
| RNA identifier | `MESH_OT_bevel` |
| Display name | Bevel |
| RNA base | `OperatorProperties` |
| Keyword-property records | 19 |

## Parameters

### `offset_type` — ENUM

The method for determining the size of the bevel

| Metadata | Value |
| --- | --- |
| `name` | "Width Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "OFFSET" |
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
| `OFFSET` | Offset | 0 | Amount is offset of new edges from original |
| `WIDTH` | Width | 1 | Amount is width of new face |
| `DEPTH` | Depth | 2 | Amount is perpendicular distance from original edge to bevel face |
| `PERCENT` | Percent | 3 | Amount is percent of adjacent edge length |
| `ABSOLUTE` | Absolute | 4 | Amount is absolute distance along adjacent edge |

### `offset` — FLOAT

Bevel amount

| Metadata | Value |
| --- | --- |
| `name` | "Width" |
| `subtype` | "DISTANCE" |
| `unit` | "LENGTH" |
| `default` | 0.0 |
| `hard_min` | 0.0 |
| `hard_max` | 1000000.0 |
| `soft_min` | 0.0 |
| `soft_max` | 100.0 |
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

### `profile_type` — ENUM

The type of shape used to rebuild a beveled section

| Metadata | Value |
| --- | --- |
| `name` | "Profile Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SUPERELLIPSE" |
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
| `SUPERELLIPSE` | Superellipse | 0 | The profile can be a concave or convex curve |
| `CUSTOM` | Custom | 1 | The profile can be any arbitrary path between its endpoints |

### `offset_pct` — FLOAT

Bevel amount for percentage method

| Metadata | Value |
| --- | --- |
| `name` | "Width Percent" |
| `subtype` | "PERCENTAGE" |
| `unit` | "NONE" |
| `default` | 0.0 |
| `hard_min` | 0.0 |
| `hard_max` | 100.0 |
| `soft_min` | 0.0 |
| `soft_max` | 100.0 |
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

### `segments` — INT

Segments for curved edge

| Metadata | Value |
| --- | --- |
| `name` | "Segments" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 1 |
| `hard_max` | 1000 |
| `soft_min` | 1 |
| `soft_max` | 100 |
| `step` | 1 |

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

### `profile` — FLOAT

Controls profile shape (0.5 = round)

| Metadata | Value |
| --- | --- |
| `name` | "Profile" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.5 |
| `hard_min` | 0.0 |
| `hard_max` | 1.0 |
| `soft_min` | 0.0 |
| `soft_max` | 1.0 |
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

### `affect` — ENUM

Affect edges or vertices

| Metadata | Value |
| --- | --- |
| `name` | "Affect" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "EDGES" |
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
| `VERTICES` | Vertices | 0 | Affect only vertices |
| `EDGES` | Edges | 1 | Affect only edges |

### `clamp_overlap` — BOOLEAN

Do not allow beveled edges/vertices to overlap each other

| Metadata | Value |
| --- | --- |
| `name` | "Clamp Overlap" |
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

### `loop_slide` — BOOLEAN

Prefer sliding along edges to even widths

| Metadata | Value |
| --- | --- |
| `name` | "Loop Slide" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | true |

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

### `mark_seam` — BOOLEAN

Mark Seams along beveled edges

| Metadata | Value |
| --- | --- |
| `name` | "Mark Seams" |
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

### `mark_sharp` — BOOLEAN

Mark beveled edges as sharp

| Metadata | Value |
| --- | --- |
| `name` | "Mark Sharp" |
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

### `material` — INT

Material for bevel faces (-1 means use adjacent faces)

| Metadata | Value |
| --- | --- |
| `name` | "Material Index" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | -1 |
| `hard_min` | -1 |
| `hard_max` | 2147483647 |
| `soft_min` | -1 |
| `soft_max` | 100 |
| `step` | 1 |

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

### `harden_normals` — BOOLEAN

Match normals of new faces to adjacent faces

| Metadata | Value |
| --- | --- |
| `name` | "Harden Normals" |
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

### `face_strength_mode` — ENUM

Whether to set face strength, and which faces to set face strength on

| Metadata | Value |
| --- | --- |
| `name` | "Face Strength Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NONE" |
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
| `NONE` | None | 0 | Do not set face strength |
| `NEW` | New | 1 | Set face strength on new faces only |
| `AFFECTED` | Affected | 2 | Set face strength on new and modified faces only |
| `ALL` | All | 3 | Set face strength on all faces |

### `miter_outer` — ENUM

Pattern to use for outside of miters

| Metadata | Value |
| --- | --- |
| `name` | "Outer Miter" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SHARP" |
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
| `SHARP` | Sharp | 0 | Outside of miter is sharp |
| `PATCH` | Patch | 1 | Outside of miter is squared-off patch |
| `ARC` | Arc | 2 | Outside of miter is arc |

### `miter_inner` — ENUM

Pattern to use for inside of miters

| Metadata | Value |
| --- | --- |
| `name` | "Inner Miter" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SHARP" |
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
| `SHARP` | Sharp | 0 | Inside of miter is sharp |
| `ARC` | Arc | 2 | Inside of miter is arc |

### `spread` — FLOAT

Amount to spread arcs for arc inner miters

| Metadata | Value |
| --- | --- |
| `name` | "Spread" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.10000000149011612 |
| `hard_min` | 0.0 |
| `hard_max` | 1000000.0 |
| `soft_min` | 0.0 |
| `soft_max` | 100.0 |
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

### `vmesh_method` — ENUM

The method to use to create meshes at intersections

| Metadata | Value |
| --- | --- |
| `name` | "Vertex Mesh Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ADJ" |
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
| `ADJ` | Grid Fill | 0 | Default patterned fill |
| `CUTOFF` | Cutoff | 1 | A cutoff at each profile's end before the intersection |

### `release_confirm` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Confirm on Release" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | false |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
  "is_skip_save": true,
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.mesh.html#bpy.ops.mesh.bevel). Individual endpoint not verified.
