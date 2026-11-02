---
title: "bpy.ops.pose.blend_with_rest"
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

# bpy.ops.pose.blend_with_rest

Related: [pose namespace](../../Namespaces/pose.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Make the current pose more similar to, or further away from, the rest pose

| Identity | Captured value |
| --- | --- |
| RNA identifier | `POSE_OT_blend_with_rest` |
| Display name | Blend Pose with Rest Pose |
| RNA base | `OperatorProperties` |
| Keyword-property records | 5 |

## Parameters

### `factor` — FLOAT

Weighting factor for which keyframe is favored more

| Metadata | Value |
| --- | --- |
| `name` | "Factor" |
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

### `prev_frame` — INT

Frame number of keyframe immediately before the current frame

| Metadata | Value |
| --- | --- |
| `name` | "Previous Keyframe" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0 |
| `hard_min` | -1048574 |
| `hard_max` | 1048574 |
| `soft_min` | 0 |
| `soft_max` | 50 |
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

### `next_frame` — INT

Frame number of keyframe immediately after the current frame

| Metadata | Value |
| --- | --- |
| `name` | "Next Keyframe" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0 |
| `hard_min` | -1048574 |
| `hard_max` | 1048574 |
| `soft_min` | 0 |
| `soft_max` | 50 |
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

### `channels` — ENUM

Set of properties that are affected

| Metadata | Value |
| --- | --- |
| `name` | "Channels" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ALL" |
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
| `ALL` | All Properties | 0 | All properties, including transforms, bendy bone shape, and custom properties |
| `LOC` | Location | 1 | Location only |
| `ROT` | Rotation | 2 | Rotation only |
| `SIZE` | Scale | 3 | Scale only |
| `BBONE` | Bendy Bone | 4 | Bendy Bone shape properties |
| `CUSTOM` | Custom Properties | 5 | Custom properties |

### `axis_lock` — ENUM

Transform axis to restrict effects to

| Metadata | Value |
| --- | --- |
| `name` | "Axis Lock" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "FREE" |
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
| `FREE` | Free | 0 | All axes are affected |
| `X` | X | 1 | Only X-axis transforms are affected |
| `Y` | Y | 2 | Only Y-axis transforms are affected |
| `Z` | Z | 4 | Only Z-axis transforms are affected |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.pose.html#bpy.ops.pose.blend_with_rest). Individual endpoint not verified.
