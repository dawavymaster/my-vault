---
title: "bpy.ops.clip.detect_features"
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

# bpy.ops.clip.detect_features

Related: [clip namespace](../../Namespaces/clip.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Automatically detect features and place markers to track

| Identity | Captured value |
| --- | --- |
| RNA identifier | `CLIP_OT_detect_features` |
| Display name | Detect Features |
| RNA base | `OperatorProperties` |
| Keyword-property records | 4 |

## Parameters

### `placement` — ENUM

Placement for detected features

| Metadata | Value |
| --- | --- |
| `name` | "Placement" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "FRAME" |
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
| `FRAME` | Whole Frame | 0 | Place markers across the whole frame |
| `INSIDE_GPENCIL` | Inside Annotated Area | 1 | Place markers only inside areas outlined with the Annotation tool |
| `OUTSIDE_GPENCIL` | Outside Annotated Area | 2 | Place markers only outside areas outlined with the Annotation tool |

### `margin` — INT

Only features further than margin pixels from the image edges are considered

| Metadata | Value |
| --- | --- |
| `name` | "Margin" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 16 |
| `hard_min` | 0 |
| `hard_max` | 2147483647 |
| `soft_min` | 0 |
| `soft_max` | 300 |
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

### `threshold` — FLOAT

Threshold level to consider feature good enough for tracking

| Metadata | Value |
| --- | --- |
| `name` | "Threshold" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.5 |
| `hard_min` | 9.999999747378752e-05 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 9.999999747378752e-05 |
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

### `min_distance` — INT

Minimal distance accepted between two features

| Metadata | Value |
| --- | --- |
| `name` | "Distance" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 120 |
| `hard_min` | 0 |
| `hard_max` | 2147483647 |
| `soft_min` | 0 |
| `soft_max` | 300 |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.clip.html#bpy.ops.clip.detect_features). Individual endpoint not verified.
