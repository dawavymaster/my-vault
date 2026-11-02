---
title: "bpy.ops.gpencil.annotate"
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

# bpy.ops.gpencil.annotate

Related: [gpencil namespace](../../Namespaces/gpencil.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Make annotations on the active data

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GPENCIL_OT_annotate` |
| Display name | Annotation Draw |
| RNA base | `OperatorProperties` |
| Keyword-property records | 8 |

## Parameters

### `mode` — ENUM

Way to interpret mouse movements

| Metadata | Value |
| --- | --- |
| `name` | "Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "DRAW" |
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
| `DRAW` | Draw Freehand | 0 | Draw freehand stroke(s) |
| `DRAW_STRAIGHT` | Draw Straight Lines | 2 | Draw straight line segment(s) |
| `DRAW_POLY` | Draw Poly Line | 3 | Click to place endpoints of straight line segments (connected) |
| `ERASER` | Eraser | 1 | Erase Annotation strokes |

### `arrowstyle_start` — ENUM

Stroke start style

| Metadata | Value |
| --- | --- |
| `name` | "Start Arrow Style" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NONE" |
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
| `NONE` | None | 0 | Don't use any arrow/style in corner |
| `ARROW` | Arrow | 4 | Use closed arrow style |
| `ARROW_OPEN` | Open Arrow | 3 | Use open arrow style |
| `ARROW_OPEN_INVERTED` | Segment | 2 | Use perpendicular segment style |
| `DIAMOND` | Square | 6 | Use square style |

### `arrowstyle_end` — ENUM

Stroke end style

| Metadata | Value |
| --- | --- |
| `name` | "End Arrow Style" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NONE" |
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
| `NONE` | None | 0 | Don't use any arrow/style in corner |
| `ARROW` | Arrow | 4 | Use closed arrow style |
| `ARROW_OPEN` | Open Arrow | 3 | Use open arrow style |
| `ARROW_OPEN_INVERTED` | Segment | 2 | Use perpendicular segment style |
| `DIAMOND` | Square | 6 | Use square style |

### `use_stabilizer` — BOOLEAN

Helper to draw smooth and clean lines. Press Shift for an invert effect (even if this option is not active)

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

### `stabilizer_factor` — FLOAT

Higher values gives a smoother stroke

| Metadata | Value |
| --- | --- |
| `name` | "Stabilizer Stroke Factor" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.75 |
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

### `stabilizer_radius` — INT

Minimum distance from last point before stroke continues

| Metadata | Value |
| --- | --- |
| `name` | "Stabilizer Stroke Radius" |
| `subtype` | "PIXEL" |
| `unit` | "NONE" |
| `default` | 35 |
| `hard_min` | 0 |
| `hard_max` | 200 |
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

Wait for first click instead of painting immediately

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

## Typed relationships

- [`stroke` → OperatorStrokeElement](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/OperatorStrokeElement.md) (RNA fixed type).

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.gpencil.html#bpy.ops.gpencil.annotate). Individual endpoint not verified.
