---
title: "bpy.ops.object.grease_pencil_add"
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

# bpy.ops.object.grease_pencil_add

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add a Grease Pencil object to the scene

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_grease_pencil_add` |
| Display name | Add Grease Pencil |
| RNA base | `OperatorProperties` |
| Keyword-property records | 10 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "EMPTY" |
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
| `EMPTY` | Blank | 0 | Create an empty Grease Pencil object |
| `STROKE` | Stroke | 1 | Create a simple stroke with basic colors |
| `MONKEY` | Monkey | 2 | Construct a Suzanne Grease Pencil object |
| `LINEART_SCENE` | Scene Line Art | 3 | Quickly set up Line Art for the entire scene |
| `LINEART_COLLECTION` | Collection Line Art | 5 | Quickly set up Line Art for the active collection |
| `LINEART_OBJECT` | Object Line Art | 4 | Quickly set up Line Art for the active object |

### `use_in_front` — BOOLEAN

Show Line Art Grease Pencil in front of everything

| Metadata | Value |
| --- | --- |
| `name` | "Show In Front" |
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

### `stroke_depth_offset` — FLOAT

Stroke offset for the Line Art modifier

| Metadata | Value |
| --- | --- |
| `name` | "Stroke Offset" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.05000000074505806 |
| `hard_min` | 0.0 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.0 |
| `soft_max` | 0.5 |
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

### `use_lights` — BOOLEAN

Use lights for this Grease Pencil object

| Metadata | Value |
| --- | --- |
| `name` | "Use Lights" |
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

### `stroke_depth_order` — ENUM

Defines how the strokes are ordered in 3D space (for objects not displayed 'In Front')

| Metadata | Value |
| --- | --- |
| `name` | "Stroke Depth Order" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "3D" |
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
| `2D` | 2D Layers | 0 | Display strokes using Grease Pencil layers to define order |
| `3D` | 3D Location | 1 | Display strokes using real 3D position in 3D space |

### `radius` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Radius" |
| `subtype` | "DISTANCE" |
| `unit` | "LENGTH" |
| `default` | 1.0 |
| `hard_min` | 0.0 |
| `hard_max` | 999999995904.0 |
| `soft_min` | 0.0010000000474974513 |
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

### `align` — ENUM

The alignment of the new object

| Metadata | Value |
| --- | --- |
| `name` | "Align" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "WORLD" |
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
| `WORLD` | World | 0 | Align the new object to the world |
| `VIEW` | View | 1 | Align the new object to the view |
| `CURSOR` | 3D Cursor | 2 | Use the 3D cursor orientation for the new object |

### `location` — FLOAT

Location for the newly added object

| Metadata | Value |
| --- | --- |
| `name` | "Location" |
| `subtype` | "XYZ_LENGTH" |
| `unit` | "LENGTH" |
| `default_array` | [0.0, 0.0, 0.0] |
| `array_length` | 3 |
| `array_dimensions` | [3, 0, 0] |
| `hard_min` | -999999995904.0 |
| `hard_max` | 999999995904.0 |
| `soft_min` | -1000.0 |
| `soft_max` | 1000.0 |
| `step` | 1.0 |
| `precision` | 3 |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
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

### `rotation` — FLOAT

Rotation for the newly added object

| Metadata | Value |
| --- | --- |
| `name` | "Rotation" |
| `subtype` | "EULER" |
| `unit` | "ROTATION" |
| `default_array` | [0.0, 0.0, 0.0] |
| `array_length` | 3 |
| `array_dimensions` | [3, 0, 0] |
| `hard_min` | -999999995904.0 |
| `hard_max` | 999999995904.0 |
| `soft_min` | -6.2831854820251465 |
| `soft_max` | 6.2831854820251465 |
| `step` | 10.0 |
| `precision` | 3 |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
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

### `scale` — FLOAT

Scale for the newly added object

| Metadata | Value |
| --- | --- |
| `name` | "Scale" |
| `subtype` | "XYZ_LENGTH" |
| `unit` | "LENGTH" |
| `default_array` | [0.0, 0.0, 0.0] |
| `array_length` | 3 |
| `array_dimensions` | [3, 0, 0] |
| `hard_min` | -999999995904.0 |
| `hard_max` | 999999995904.0 |
| `soft_min` | -1000.0 |
| `soft_max` | 1000.0 |
| `step` | 1.0 |
| `precision` | 3 |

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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.grease_pencil_add). Individual endpoint not verified.
