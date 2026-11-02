---
title: "bpy.ops.geometry.attribute_convert"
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

# bpy.ops.geometry.attribute_convert

Related: [geometry namespace](../../Namespaces/geometry.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Change how the attribute is stored

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GEOMETRY_OT_attribute_convert` |
| Display name | Convert Attribute |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `mode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "GENERIC" |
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
| `GENERIC` | Generic | 0 |  |
| `VERTEX_GROUP` | Vertex Group | 1 |  |

### `domain` — ENUM

Which geometry element to move the attribute to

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
| `POINT` | Point | 0 | Attribute on point |
| `EDGE` | Edge | 1 | Attribute on mesh edge |
| `FACE` | Face | 2 | Attribute on mesh faces |
| `CORNER` | Face Corner | 3 | Attribute on mesh face corner |
| `CURVE` | Spline | 4 | Attribute on spline |
| `INSTANCE` | Instance | 5 | Attribute on instance |
| `LAYER` | Layer | 6 | Attribute on Grease Pencil layer |

### `data_type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Data Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "FLOAT" |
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
| `FLOAT` | Float | 10 | Floating-point value |
| `INT` | Integer | 11 | 32-bit integer |
| `FLOAT_VECTOR` | Vector | 48 | 3D vector with floating-point values |
| `FLOAT_COLOR` | Color | 47 | RGBA color with 32-bit floating-point values |
| `BYTE_COLOR` | Byte Color | 17 | RGBA color with 8-bit positive integer values |
| `STRING` | String | 12 | Text string |
| `BOOLEAN` | Boolean | 50 | True or false |
| `FLOAT2` | 2D Vector | 49 | 2D vector with floating-point values |
| `INT8` | 8-Bit Integer | 45 | Smaller integer with a range from -128 to 127 |
| `INT16_2D` | 2D 16-Bit Integer Vector | 22 | 16-bit signed integer vector |
| `INT32_2D` | 2D Integer Vector | 46 | 32-bit signed integer vector |
| `QUATERNION` | Quaternion | 52 | Floating point quaternion rotation |
| `FLOAT4X4` | 4x4 Matrix | 20 | Floating point matrix |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.geometry.html#bpy.ops.geometry.attribute_convert). Individual endpoint not verified.
