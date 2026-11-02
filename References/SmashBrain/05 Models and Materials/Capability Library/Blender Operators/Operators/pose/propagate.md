---
title: "bpy.ops.pose.propagate"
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

# bpy.ops.pose.propagate

Related: [pose namespace](../../Namespaces/pose.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Copy selected aspects of the current pose to subsequent poses already keyframed

| Identity | Captured value |
| --- | --- |
| RNA identifier | `POSE_OT_propagate` |
| Display name | Propagate Pose |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `mode` — ENUM

Method used to determine when to stop propagating pose to keyframes

| Metadata | Value |
| --- | --- |
| `name` | "Terminate Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NEXT_KEY" |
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
| `NEXT_KEY` | To Next Keyframe | 1 | Propagate pose to first keyframe following the current frame only |
| `LAST_KEY` | To Last Keyframe | 0 | Propagate pose to the last keyframe only (i.e. making action cyclic) |
| `BEFORE_FRAME` | Before Frame | 2 | Propagate pose to all keyframes between current frame and 'Frame' property |
| `BEFORE_END` | Before Last Keyframe | 3 | Propagate pose to all keyframes from current frame until no more are found |
| `SELECTED_KEYS` | On Selected Keyframes | 4 | Propagate pose to all selected keyframes |
| `SELECTED_MARKERS` | On Selected Markers | 5 | Propagate pose to all keyframes occurring on frames with Scene Markers after the current frame |

### `end_frame` — FLOAT

Frame to stop propagating frames to (for 'Before Frame' mode)

| Metadata | Value |
| --- | --- |
| `name` | "End Frame" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 250.0 |
| `hard_min` | 1.1754943508222875e-38 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 1.0 |
| `soft_max` | 250.0 |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.pose.html#bpy.ops.pose.propagate). Individual endpoint not verified.
