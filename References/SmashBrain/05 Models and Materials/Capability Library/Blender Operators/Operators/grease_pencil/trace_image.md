---
title: "bpy.ops.grease_pencil.trace_image"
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

# bpy.ops.grease_pencil.trace_image

Related: [grease_pencil namespace](../../Namespaces/grease_pencil.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Extract Grease Pencil strokes from image

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GREASE_PENCIL_OT_trace_image` |
| Display name | Trace Image to Grease Pencil |
| RNA base | `OperatorProperties` |
| Keyword-property records | 7 |

## Parameters

### `target` — ENUM

Target Grease Pencil

| Metadata | Value |
| --- | --- |
| `name` | "Target Object" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NEW" |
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
| `NEW` | New Object | 0 |  |
| `SELECTED` | Selected Object | 1 |  |

### `radius` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Radius" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.009999999776482582 |
| `hard_min` | 0.0010000000474974513 |
| `hard_max` | 1.0 |
| `soft_min` | 0.0010000000474974513 |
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

### `threshold` — FLOAT

Determine the lightness threshold above which strokes are generated

| Metadata | Value |
| --- | --- |
| `name` | "Color Threshold" |
| `subtype` | "FACTOR" |
| `unit` | "NONE" |
| `default` | 0.5 |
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

### `turnpolicy` — ENUM

Determines how to resolve ambiguities during decomposition of bitmaps into paths

| Metadata | Value |
| --- | --- |
| `name` | "Turn Policy" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "MINORITY" |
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
| `FOREGROUND` | Foreground | 0 | Prefers to connect foreground components |
| `BACKGROUND` | Background | 1 | Prefers to connect background components |
| `LEFT` | Left | 2 | Always take a left turn |
| `RIGHT` | Right | 3 | Always take a right turn |
| `MINORITY` | Minority | 4 | Prefers to connect the color that occurs least frequently in the local neighborhood of the current position |
| `MAJORITY` | Majority | 5 | Prefers to connect the color that occurs most frequently in the local neighborhood of the current position |
| `RANDOM` | Random | 6 | Choose pseudo-randomly |

### `mode` — ENUM

Determines if trace simple image or full sequence

| Metadata | Value |
| --- | --- |
| `name` | "Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SINGLE" |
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
| `SINGLE` | Single | 0 | Trace the current frame of the image |
| `SEQUENCE` | Sequence | 1 | Trace full sequence |

### `use_current_frame` — BOOLEAN

Trace Image starting in current image frame

| Metadata | Value |
| --- | --- |
| `name` | "Start At Current Frame" |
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

### `frame_number` — INT

Used to trace only one frame of the image sequence, set to zero to trace all

| Metadata | Value |
| --- | --- |
| `name` | "Trace Frame" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0 |
| `hard_min` | 0 |
| `hard_max` | 9999 |
| `soft_min` | 0 |
| `soft_max` | 9999 |
| `step` | 1 |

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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.grease_pencil.html#bpy.ops.grease_pencil.trace_image). Individual endpoint not verified.
