---
title: "bpy.ops.sculpt.trim_lasso_gesture"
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

# bpy.ops.sculpt.trim_lasso_gesture

Related: [sculpt namespace](../../Namespaces/sculpt.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Execute a boolean operation on the mesh and a shape defined by the cursor

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCULPT_OT_trim_lasso_gesture` |
| Display name | Trim Lasso Gesture |
| RNA base | `OperatorProperties` |
| Keyword-property records | 11 |

## Parameters

### `path` — COLLECTION

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Path" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "OperatorMousePath" |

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

### `use_smooth_stroke` — BOOLEAN

Selection lags behind mouse and follows a smoother path

| Metadata | Value |
| --- | --- |
| `name` | "Stabilize Stroke" |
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

### `smooth_stroke_factor` — FLOAT

Higher values gives a smoother stroke

| Metadata | Value |
| --- | --- |
| `name` | "Smooth Stroke Factor" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.75 |
| `hard_min` | 0.5 |
| `hard_max` | 0.9900000095367432 |
| `soft_min` | 0.5 |
| `soft_max` | 0.9900000095367432 |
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

### `smooth_stroke_radius` — INT

Minimum distance from last point before selection continues

| Metadata | Value |
| --- | --- |
| `name` | "Smooth Stroke Radius" |
| `subtype` | "PIXEL" |
| `unit` | "NONE" |
| `default` | 35 |
| `hard_min` | 10 |
| `hard_max` | 200 |
| `soft_min` | 10 |
| `soft_max` | 200 |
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

### `use_front_faces_only` — BOOLEAN

Affect only faces facing towards the view

| Metadata | Value |
| --- | --- |
| `name` | "Front Faces Only" |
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

### `location` — INT

Mouse location

| Metadata | Value |
| --- | --- |
| `name` | "Location" |
| `subtype` | "XYZ" |
| `unit` | "NONE" |
| `default_array` | [0, 0] |
| `array_length` | 2 |
| `array_dimensions` | [2, 0, 0] |
| `hard_min` | -2147483648 |
| `hard_max` | 2147483647 |
| `soft_min` | -2147483648 |
| `soft_max` | 2147483647 |
| `step` | 1 |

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
  "is_array": true
}
```

### `trim_mode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Trim Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "DIFFERENCE" |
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
| `DIFFERENCE` | Difference | 1 | Use a difference boolean operation |
| `UNION` | Union | 2 | Use a union boolean operation |
| `JOIN` | Join | 3 | Join the new mesh as separate geometry, without performing any boolean operation |

### `use_cursor_depth` — BOOLEAN

Use cursor location and radius for the dimensions and position of the trimming shape

| Metadata | Value |
| --- | --- |
| `name` | "Use Cursor for Depth" |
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

### `trim_orientation` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Shape Orientation" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "VIEW" |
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
| `VIEW` | View | 0 | Use the view to orientate the trimming shape |
| `SURFACE` | Surface | 1 | Use the surface normal to orientate the trimming shape |

### `trim_extrude_mode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Extrude Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "FIXED" |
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
| `PROJECT` | Project | 0 | Align trim geometry with the perspective of the current view for a tapered shape |
| `FIXED` | Fixed | 1 | Align trim geometry orthogonally for a shape with 90 degree angles |

### `trim_solver` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Solver" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "FAST" |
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
| `EXACT` | Exact | 0 | Use the exact boolean solver |
| `FAST` | Fast | 1 | Use the fast float boolean solver |

## Typed relationships

- [`path` → OperatorMousePath](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/OperatorMousePath.md) (RNA fixed type).

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.sculpt.html#bpy.ops.sculpt.trim_lasso_gesture). Individual endpoint not verified.
