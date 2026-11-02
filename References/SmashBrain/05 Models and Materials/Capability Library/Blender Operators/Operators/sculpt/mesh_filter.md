---
title: "bpy.ops.sculpt.mesh_filter"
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

# bpy.ops.sculpt.mesh_filter

Related: [sculpt namespace](../../Namespaces/sculpt.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Applies a filter to modify the current mesh

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCULPT_OT_mesh_filter` |
| Display name | Filter Mesh |
| RNA base | `OperatorProperties` |
| Keyword-property records | 13 |

## Parameters

### `start_mouse` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Starting Mouse" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_array` | [0, 0] |
| `array_length` | 2 |
| `array_dimensions` | [2, 0, 0] |
| `hard_min` | 0 |
| `hard_max` | 16384 |
| `soft_min` | 0 |
| `soft_max` | 16384 |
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
  "is_array": true
}
```

### `area_normal_radius` — FLOAT

Radius used for calculating area normal on initial click,
in percentage of brush radius

| Metadata | Value |
| --- | --- |
| `name` | "Normal Radius" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.25 |
| `hard_min` | 0.0010000000474974513 |
| `hard_max` | 5.0 |
| `soft_min` | 0.009999999776482582 |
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

### `strength` — FLOAT

Filter strength

| Metadata | Value |
| --- | --- |
| `name` | "Strength" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | -10.0 |
| `hard_max` | 10.0 |
| `soft_min` | -10.0 |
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

### `iteration_count` — INT

How many times to repeat the filter

| Metadata | Value |
| --- | --- |
| `name` | "Repeat" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 1 |
| `hard_max` | 10000 |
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

### `event_history` — COLLECTION

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "OperatorStrokeElement" |

Property flags (not operator registration options):

```json
{
  "is_readonly": true,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
  "is_skip_save": true,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

### `type` — ENUM

Operation that is going to be applied to the mesh

| Metadata | Value |
| --- | --- |
| `name` | "Filter Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "INFLATE" |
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
| `SMOOTH` | Smooth | 0 | Smooth mesh |
| `SCALE` | Scale | 1 | Scale mesh |
| `INFLATE` | Inflate | 2 | Inflate mesh |
| `SPHERE` | Sphere | 3 | Morph into sphere |
| `RANDOM` | Random | 4 | Randomize vertex positions |
| `RELAX` | Relax | 5 | Relax mesh |
| `RELAX_FACE_SETS` | Relax Face Sets | 6 | Smooth the edges of all the Face Sets |
| `SURFACE_SMOOTH` | Surface Smooth | 7 | Smooth the surface of the mesh, preserving the volume |
| `SHARPEN` | Sharpen | 8 | Sharpen the cavities of the mesh |
| `ENHANCE_DETAILS` | Enhance Details | 9 | Enhance the high frequency surface detail |
| `ERASE_DISPLACEMENT` | Erase Displacement | 10 | Deletes the displacement of the Multires Modifier |

### `deform_axis` — ENUM

Apply the deformation in the selected axis

| Metadata | Value |
| --- | --- |
| `name` | "Deform Axis" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_flag` | ["X", "Y", "Z"] |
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
| `X` | X | 1 | Deform in the X axis |
| `Y` | Y | 2 | Deform in the Y axis |
| `Z` | Z | 4 | Deform in the Z axis |

### `orientation` — ENUM

Orientation of the axis to limit the filter displacement

| Metadata | Value |
| --- | --- |
| `name` | "Orientation" |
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
| `LOCAL` | Local | 0 | Use the local axis to limit the displacement |
| `WORLD` | World | 1 | Use the global axis to limit the displacement |
| `VIEW` | View | 2 | Use the view axis to limit the displacement |

### `surface_smooth_shape_preservation` — FLOAT

How much of the original shape is preserved when smoothing

| Metadata | Value |
| --- | --- |
| `name` | "Shape Preservation" |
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

### `surface_smooth_current_vertex` — FLOAT

How much the position of each individual vertex influences the final result

| Metadata | Value |
| --- | --- |
| `name` | "Per Vertex Displacement" |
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

### `sharpen_smooth_ratio` — FLOAT

How much smoothing is applied to polished surfaces

| Metadata | Value |
| --- | --- |
| `name` | "Smooth Ratio" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.3499999940395355 |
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

### `sharpen_intensify_detail_strength` — FLOAT

How much creases and valleys are intensified

| Metadata | Value |
| --- | --- |
| `name` | "Intensify Details" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.0 |
| `hard_min` | 0.0 |
| `hard_max` | 10.0 |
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

### `sharpen_curvature_smooth_iterations` — INT

How much smooth the resulting shape is, ignoring high frequency details

| Metadata | Value |
| --- | --- |
| `name` | "Curvature Smooth Iterations" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0 |
| `hard_min` | 0 |
| `hard_max` | 10 |
| `soft_min` | 0 |
| `soft_max` | 10 |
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

## Typed relationships

- [`event_history` → OperatorStrokeElement](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/OperatorStrokeElement.md) (RNA fixed type).

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.sculpt.html#bpy.ops.sculpt.mesh_filter). Individual endpoint not verified.
