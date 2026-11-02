---
title: "bpy.ops.curves.draw"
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

# bpy.ops.curves.draw

Related: [curves namespace](../../Namespaces/curves.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Draw a freehand curve

| Identity | Captured value |
| --- | --- |
| RNA identifier | `CURVES_OT_draw` |
| Display name | Draw Curves |
| RNA base | `OperatorProperties` |
| Keyword-property records | 8 |

## Parameters

### `error_threshold` — FLOAT

Error distance threshold (in object units)

| Metadata | Value |
| --- | --- |
| `name` | "Error" |
| `subtype` | "DISTANCE" |
| `unit` | "LENGTH" |
| `default` | 0.0 |
| `hard_min` | 0.0 |
| `hard_max` | 10.0 |
| `soft_min` | 0.0 |
| `soft_max` | 10.0 |
| `step` | 1.0 |
| `precision` | 4 |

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

### `fit_method` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Fit Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "REFIT" |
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
| `REFIT` | Refit | 0 | Incrementally refit the curve (high quality) |
| `SPLIT` | Split | 1 | Split the curve until the tolerance is met (fast) |

### `corner_angle` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Corner Angle" |
| `subtype` | "ANGLE" |
| `unit` | "ROTATION" |
| `default` | 1.2217304706573486 |
| `hard_min` | 0.0 |
| `hard_max` | 3.1415927410125732 |
| `soft_min` | 0.0 |
| `soft_max` | 3.1415927410125732 |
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

### `use_cyclic` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Cyclic" |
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

### `stroke` — COLLECTION

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Stroke" |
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

### `wait_for_input` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Wait for Input" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | true |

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

### `is_curve_2d` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Curve 2D" |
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

### `bezier_as_nurbs` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "As NURBS" |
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

## Typed relationships

- [`stroke` → OperatorStrokeElement](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/OperatorStrokeElement.md) (RNA fixed type).

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.curves.html#bpy.ops.curves.draw). Individual endpoint not verified.
