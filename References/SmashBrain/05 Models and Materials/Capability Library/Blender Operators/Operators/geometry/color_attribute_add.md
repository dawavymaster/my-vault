---
title: "bpy.ops.geometry.color_attribute_add"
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

# bpy.ops.geometry.color_attribute_add

Related: [geometry namespace](../../Namespaces/geometry.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add color attribute to geometry

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GEOMETRY_OT_color_attribute_add` |
| Display name | Add Color Attribute |
| RNA base | `OperatorProperties` |
| Keyword-property records | 4 |

## Parameters

### `name` — STRING

Name of new color attribute

| Metadata | Value |
| --- | --- |
| `name` | "Name" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "" |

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

### `color` — FLOAT

Default fill color

| Metadata | Value |
| --- | --- |
| `name` | "Color" |
| `subtype` | "COLOR" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.geometry.html#bpy.ops.geometry.color_attribute_add). Individual endpoint not verified.
