---
title: "bpy.ops.grease_pencil.interpolate_sequence"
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

# bpy.ops.grease_pencil.interpolate_sequence

Related: [grease_pencil namespace](../../Namespaces/grease_pencil.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Generate 'in-betweens' to smoothly interpolate between Grease Pencil frames

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GREASE_PENCIL_OT_interpolate_sequence` |
| Display name | Interpolate Sequence |
| RNA base | `OperatorProperties` |
| Keyword-property records | 12 |

## Parameters

### `step` — INT

Number of frames between generated interpolated frames

| Metadata | Value |
| --- | --- |
| `name` | "Step" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 1 |
| `hard_max` | 1048574 |
| `soft_min` | 1 |
| `soft_max` | 1048574 |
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

### `layers` — ENUM

Layers included in the interpolation

| Metadata | Value |
| --- | --- |
| `name` | "Layer" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ACTIVE" |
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
| `ACTIVE` | Active | 0 |  |
| `ALL` | All Layers | 1 |  |

### `exclude_breakdowns` — BOOLEAN

Exclude existing Breakdowns keyframes as interpolation extremes

| Metadata | Value |
| --- | --- |
| `name` | "Exclude Breakdowns" |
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

### `use_selection` — BOOLEAN

Use only selected strokes for interpolating

| Metadata | Value |
| --- | --- |
| `name` | "Use Selection" |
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

### `flip` — ENUM

Invert destination stroke to match start and end with source stroke

| Metadata | Value |
| --- | --- |
| `name` | "Flip Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "AUTO" |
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
| `NONE` | No Flip | 0 |  |
| `FLIP` | Flip | 1 |  |
| `AUTO` | Automatic | 2 |  |

### `smooth_steps` — INT

Number of times to smooth newly created strokes

| Metadata | Value |
| --- | --- |
| `name` | "Iterations" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 1 |
| `hard_max` | 3 |
| `soft_min` | 1 |
| `soft_max` | 3 |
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

### `smooth_factor` — FLOAT

Amount of smoothing to apply to interpolated strokes, to reduce jitter/noise

| Metadata | Value |
| --- | --- |
| `name` | "Smooth" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.0 |
| `hard_min` | 0.0 |
| `hard_max` | 2.0 |
| `soft_min` | 0.0 |
| `soft_max` | 2.0 |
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

### `type` — ENUM

Interpolation method to use the next time 'Interpolate Sequence' is run

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "LINEAR" |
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
| `LINEAR` | Linear | 0 | Straight-line interpolation between A and B (i.e. no ease in/out) |
| `CUSTOM` | Custom | 1 | Custom interpolation defined using a curve map |
| `SINE` | Sinusoidal | 11 | Sinusoidal easing (weakest, almost linear but with a slight curvature) |
| `QUAD` | Quadratic | 8 | Quadratic easing |
| `CUBIC` | Cubic | 5 | Cubic easing |
| `QUART` | Quartic | 9 | Quartic easing |
| `QUINT` | Quintic | 10 | Quintic easing |
| `EXPO` | Exponential | 7 | Exponential easing (dramatic) |
| `CIRC` | Circular | 4 | Circular easing (strongest and most dynamic) |
| `BACK` | Back | 2 | Cubic easing with overshoot and settle |
| `BOUNCE` | Bounce | 3 | Exponentially decaying parabolic bounce, like when objects collide |
| `ELASTIC` | Elastic | 6 | Exponentially decaying sine wave, like an elastic band |

### `easing` — ENUM

Which ends of the segment between the preceding and following Grease Pencil frames easing interpolation is applied to

| Metadata | Value |
| --- | --- |
| `name` | "Easing" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "EASE_IN" |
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
| `AUTO` | Automatic Easing | 0 | Easing type is chosen automatically based on what the type of interpolation used (e.g. Ease In for transitional types, and Ease Out for dynamic effects) |
| `EASE_IN` | Ease In | 1 | Only on the end closest to the next keyframe |
| `EASE_OUT` | Ease Out | 2 | Only on the end closest to the first keyframe |
| `EASE_IN_OUT` | Ease In and Out | 3 | Segment between both keyframes |

### `back` — FLOAT

Amount of overshoot for 'back' easing

| Metadata | Value |
| --- | --- |
| `name` | "Back" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.7020000219345093 |
| `hard_min` | 0.0 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.0 |
| `soft_max` | 3.4028234663852886e+38 |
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

### `amplitude` — FLOAT

Amount to boost elastic bounces for 'elastic' easing

| Metadata | Value |
| --- | --- |
| `name` | "Amplitude" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.15000000596046448 |
| `hard_min` | 0.0 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.0 |
| `soft_max` | 3.4028234663852886e+38 |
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

### `period` — FLOAT

Time between bounces for elastic easing

| Metadata | Value |
| --- | --- |
| `name` | "Period" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.15000000596046448 |
| `hard_min` | -3.4028234663852886e+38 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | -3.4028234663852886e+38 |
| `soft_max` | 3.4028234663852886e+38 |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.grease_pencil.html#bpy.ops.grease_pencil.interpolate_sequence). Individual endpoint not verified.
