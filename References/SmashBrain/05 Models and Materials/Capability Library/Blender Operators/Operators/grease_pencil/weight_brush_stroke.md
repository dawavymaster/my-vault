---
title: "bpy.ops.grease_pencil.weight_brush_stroke"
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

# bpy.ops.grease_pencil.weight_brush_stroke

Related: [grease_pencil namespace](../../Namespaces/grease_pencil.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Draw weight on stroke points in the active Grease Pencil object

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GREASE_PENCIL_OT_weight_brush_stroke` |
| Display name | Grease Pencil Paint Weight |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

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

### `mode` — ENUM

Action taken when a paint stroke is made

| Metadata | Value |
| --- | --- |
| `name` | "Stroke Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NORMAL" |
| `default_validation` | "matches-static-enum-identifiers" |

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
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `NORMAL` | Regular | 0 | Apply brush normally |
| `INVERT` | Invert | 1 | Invert action of brush for duration of stroke |
| `SMOOTH` | Smooth | 2 | Switch brush to smooth mode for duration of stroke |
| `ERASE` | Erase | 3 | Switch brush to erase mode for duration of stroke |

### `pen_flip` — BOOLEAN

Whether a tablet's eraser mode is being used

| Metadata | Value |
| --- | --- |
| `name` | "Pen Flip" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.grease_pencil.html#bpy.ops.grease_pencil.weight_brush_stroke). Individual endpoint not verified.
