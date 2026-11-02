---
title: "bpy.ops.action.interpolation_type"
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

# bpy.ops.action.interpolation_type

Related: [action namespace](../../Namespaces/action.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Set interpolation mode for the F-Curve segments starting from the selected keyframes

| Identity | Captured value |
| --- | --- |
| RNA identifier | `ACTION_OT_interpolation_type` |
| Display name | Set Keyframe Interpolation |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "CONSTANT" |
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
| `CONSTANT` | Constant | 0 | No interpolation, value of A gets held until B is encountered |
| `LINEAR` | Linear | 1 | Straight-line interpolation between A and B (i.e. no ease in/out) |
| `BEZIER` | Bézier | 2 | Smooth interpolation between A and B, with some control over curve shape |
| `SINE` | Sinusoidal | 12 | Sinusoidal easing (weakest, almost linear but with a slight curvature) |
| `QUAD` | Quadratic | 9 | Quadratic easing |
| `CUBIC` | Cubic | 6 | Cubic easing |
| `QUART` | Quartic | 10 | Quartic easing |
| `QUINT` | Quintic | 11 | Quintic easing |
| `EXPO` | Exponential | 8 | Exponential easing (dramatic) |
| `CIRC` | Circular | 5 | Circular easing (strongest and most dynamic) |
| `BACK` | Back | 3 | Cubic easing with overshoot and settle |
| `BOUNCE` | Bounce | 4 | Exponentially decaying parabolic bounce, like when objects collide |
| `ELASTIC` | Elastic | 7 | Exponentially decaying sine wave, like an elastic band |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.action.html#bpy.ops.action.interpolation_type). Individual endpoint not verified.
