---
title: "bpy.ops.paint.vertex_color_dirt"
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

# bpy.ops.paint.vertex_color_dirt

Related: [paint namespace](../../Namespaces/paint.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Generate a dirt map gradient based on cavity

| Identity | Captured value |
| --- | --- |
| RNA identifier | `PAINT_OT_vertex_color_dirt` |
| Display name | Dirty Vertex Colors |
| RNA base | `OperatorProperties` |
| Keyword-property records | 6 |

## Parameters

### `blur_strength` — FLOAT

Blur strength per iteration

| Metadata | Value |
| --- | --- |
| `name` | "Blur Strength" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 0.009999999776482582 |
| `hard_max` | 1.0 |
| `soft_min` | 0.009999999776482582 |
| `soft_max` | 1.0 |
| `step` | 3.0 |
| `precision` | 2 |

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

### `blur_iterations` — INT

Number of times to blur the colors (higher blurs more)

| Metadata | Value |
| --- | --- |
| `name` | "Blur Iterations" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 0 |
| `hard_max` | 40 |
| `soft_min` | 0 |
| `soft_max` | 40 |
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

### `clean_angle` — FLOAT

Less than 90 limits the angle used in the tonal range

| Metadata | Value |
| --- | --- |
| `name` | "Highlight Angle" |
| `subtype` | "" |
| `unit` | "ROTATION" |
| `default` | 3.1415927410125732 |
| `hard_min` | 0.0 |
| `hard_max` | 3.1415927410125732 |
| `soft_min` | 0.0 |
| `soft_max` | 3.1415927410125732 |
| `step` | 3.0 |
| `precision` | 2 |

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

### `dirt_angle` — FLOAT

Less than 90 limits the angle used in the tonal range

| Metadata | Value |
| --- | --- |
| `name` | "Dirt Angle" |
| `subtype` | "" |
| `unit` | "ROTATION" |
| `default` | 0.0 |
| `hard_min` | 0.0 |
| `hard_max` | 3.1415927410125732 |
| `soft_min` | 0.0 |
| `soft_max` | 3.1415927410125732 |
| `step` | 3.0 |
| `precision` | 2 |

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

### `dirt_only` — BOOLEAN

Don't calculate cleans for convex areas

| Metadata | Value |
| --- | --- |
| `name` | "Dirt Only" |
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

### `normalize` — BOOLEAN

Normalize the colors, increasing the contrast

| Metadata | Value |
| --- | --- |
| `name` | "Normalize" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.paint.html#bpy.ops.paint.vertex_color_dirt). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/vertexpaint_dirt.py](../../Sources/scripts/startup/bl_operators/vertexpaint_dirt.py), class `VertexPaintDirt`, line 131; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
