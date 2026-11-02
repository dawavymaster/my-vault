---
title: "bpy.ops.uv.smart_project"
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

# bpy.ops.uv.smart_project

Related: [uv namespace](../../Namespaces/uv.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Projection unwraps the selected faces of mesh objects

| Identity | Captured value |
| --- | --- |
| RNA identifier | `UV_OT_smart_project` |
| Display name | Smart UV Project |
| RNA base | `OperatorProperties` |
| Keyword-property records | 7 |

## Parameters

### `angle_limit` — FLOAT

Lower for more projection groups, higher for less distortion

| Metadata | Value |
| --- | --- |
| `name` | "Angle Limit" |
| `subtype` | "ANGLE" |
| `unit` | "ROTATION" |
| `default` | 1.1519173383712769 |
| `hard_min` | 0.0 |
| `hard_max` | 1.5707963705062866 |
| `soft_min` | 0.0 |
| `soft_max` | 1.5533430576324463 |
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

### `margin_method` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Margin Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SCALED" |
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
| `SCALED` | Scaled | 0 | Use scale of existing UVs to multiply margin |
| `ADD` | Add | 1 | Just add the margin, ignoring any UV scale |
| `FRACTION` | Fraction | 2 | Specify a precise fraction of final UV output |

### `rotate_method` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Rotation Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "AXIS_ALIGNED_Y" |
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
| `AXIS_ALIGNED` | Axis-aligned | 1 | Rotated to a minimal rectangle, either vertical or horizontal |
| `AXIS_ALIGNED_X` | Axis-aligned (Horizontal) | 2 | Rotate islands to be aligned horizontally |
| `AXIS_ALIGNED_Y` | Axis-aligned (Vertical) | 3 | Rotate islands to be aligned vertically |

### `island_margin` — FLOAT

Margin to reduce bleed from adjacent islands

| Metadata | Value |
| --- | --- |
| `name` | "Island Margin" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.0 |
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

### `area_weight` — FLOAT

Weight projection's vector by faces with larger areas

| Metadata | Value |
| --- | --- |
| `name` | "Area Weight" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.0 |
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

### `correct_aspect` — BOOLEAN

Map UVs taking aspect ratio of the image associated with the material into account

| Metadata | Value |
| --- | --- |
| `name` | "Correct Aspect" |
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

### `scale_to_bounds` — BOOLEAN

Scale UV coordinates to bounds after unwrapping

| Metadata | Value |
| --- | --- |
| `name` | "Scale to Bounds" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.uv.html#bpy.ops.uv.smart_project). Individual endpoint not verified.
