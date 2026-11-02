---
title: "bpy.ops.paint.add_texture_paint_slot"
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

# bpy.ops.paint.add_texture_paint_slot

Related: [paint namespace](../../Namespaces/paint.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add a paint slot

| Identity | Captured value |
| --- | --- |
| RNA identifier | `PAINT_OT_add_texture_paint_slot` |
| Display name | Add Paint Slot |
| RNA base | `OperatorProperties` |
| Keyword-property records | 11 |

## Parameters

### `type` — ENUM

Material layer type of new paint slot

| Metadata | Value |
| --- | --- |
| `name` | "Material Layer Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "BASE_COLOR" |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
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
| `BASE_COLOR` | Base Color | 0 |  |
| `SPECULAR` | Specular IOR Level | 1 |  |
| `ROUGHNESS` | Roughness | 2 |  |
| `METALLIC` | Metallic | 3 |  |
| `NORMAL` | Normal | 4 |  |
| `BUMP` | Bump | 5 |  |
| `DISPLACEMENT` | Displacement | 6 |  |

### `slot_type` — ENUM

Type of new paint slot

| Metadata | Value |
| --- | --- |
| `name` | "Slot Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "IMAGE" |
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
| `IMAGE` | Image | 1 |  |
| `COLOR_ATTRIBUTE` | Color Attribute | 2 |  |

### `name` — STRING

Name for new paint slot source

| Metadata | Value |
| --- | --- |
| `name` | "Name" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "Untitled" |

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
  "is_never_none": true,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

### `color` — FLOAT

Default fill color

| Metadata | Value |
| --- | --- |
| `name` | "Color" |
| `subtype` | "COLOR_GAMMA" |
| `unit` | "NONE" |
| `default_array` | [0.0, 0.0, 0.0, 1.0] |
| `array_length` | 4 |
| `array_dimensions` | [4, 0, 0] |
| `hard_min` | 0.0 |
| `hard_max` | 3.4028234663852886e+38 |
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
  "is_array": true
}
```

### `width` — INT

Image width

| Metadata | Value |
| --- | --- |
| `name` | "Width" |
| `subtype` | "PIXEL" |
| `unit` | "NONE" |
| `default` | 1024 |
| `hard_min` | 1 |
| `hard_max` | 2147483647 |
| `soft_min` | 1 |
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
  "is_array": false
}
```

### `height` — INT

Image height

| Metadata | Value |
| --- | --- |
| `name` | "Height" |
| `subtype` | "PIXEL" |
| `unit` | "NONE" |
| `default` | 1024 |
| `hard_min` | 1 |
| `hard_max` | 2147483647 |
| `soft_min` | 1 |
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
  "is_array": false
}
```

### `alpha` — BOOLEAN

Create an image with an alpha channel

| Metadata | Value |
| --- | --- |
| `name` | "Alpha" |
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

### `generated_type` — ENUM

Fill the image with a grid for UV map testing

| Metadata | Value |
| --- | --- |
| `name` | "Generated Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "BLANK" |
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
| `BLANK` | Blank | 0 | Generate a blank image |
| `UV_GRID` | UV Grid | 1 | Generated grid to test UV mappings |
| `COLOR_GRID` | Color Grid | 2 | Generated improved UV grid to test UV mappings |

### `float` — BOOLEAN

Create image with 32-bit floating-point bit depth

| Metadata | Value |
| --- | --- |
| `name` | "32-bit Float" |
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

### `domain` — ENUM

Type of element that attribute is stored on

| Metadata | Value |
| --- | --- |
| `name` | "Domain" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "POINT" |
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
| `POINT` | Vertex | 0 |  |
| `CORNER` | Face Corner | 3 |  |

### `data_type` — ENUM

Type of data stored in attribute

| Metadata | Value |
| --- | --- |
| `name` | "Data Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "FLOAT_COLOR" |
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
| `FLOAT_COLOR` | Color | 47 | RGBA color 32-bit floating-point values |
| `BYTE_COLOR` | Byte Color | 17 | RGBA color with 8-bit positive integer values |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.paint.html#bpy.ops.paint.add_texture_paint_slot). Individual endpoint not verified.
