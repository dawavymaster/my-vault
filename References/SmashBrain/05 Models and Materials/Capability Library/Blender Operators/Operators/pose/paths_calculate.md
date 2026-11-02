---
title: "bpy.ops.pose.paths_calculate"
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

# bpy.ops.pose.paths_calculate

Related: [pose namespace](../../Namespaces/pose.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Calculate paths for the selected bones

| Identity | Captured value |
| --- | --- |
| RNA identifier | `POSE_OT_paths_calculate` |
| Display name | Calculate Bone Paths |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `display_type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Display type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "RANGE" |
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
| `CURRENT_FRAME` | Around Frame | 1 | Display Paths of poses within a fixed number of frames around the current frame |
| `RANGE` | In Range | 0 | Display Paths of poses within specified range |

### `range` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Computation Range" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SCENE" |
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
| `KEYS_ALL` | All Keys | 2 | From the first keyframe to the last |
| `KEYS_SELECTED` | Selected Keys | 1 | From the first selected keyframe to the last |
| `SCENE` | Scene Frame Range | 0 | The entire Scene / Preview range |
| `MANUAL` | Manual Range | 3 | Manually determined frame range |

### `bake_location` — ENUM

Which point on the bones is used when calculating paths

| Metadata | Value |
| --- | --- |
| `name` | "Bake Location" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "HEADS" |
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
| `HEADS` | Heads | 2 | Calculate bone paths from heads |
| `TAILS` | Tails | 0 | Calculate bone paths from tails |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.pose.html#bpy.ops.pose.paths_calculate). Individual endpoint not verified.
