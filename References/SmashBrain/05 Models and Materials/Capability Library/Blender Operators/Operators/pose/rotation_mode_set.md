---
title: "bpy.ops.pose.rotation_mode_set"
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

# bpy.ops.pose.rotation_mode_set

Related: [pose namespace](../../Namespaces/pose.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Set the rotation representation used by selected bones

| Identity | Captured value |
| --- | --- |
| RNA identifier | `POSE_OT_rotation_mode_set` |
| Display name | Set Rotation Mode |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Rotation Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "QUATERNION" |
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
| `QUATERNION` | Quaternion (WXYZ) | 0 | No Gimbal Lock |
| `XYZ` | XYZ Euler | 1 | XYZ Rotation Order - prone to Gimbal Lock (default) |
| `XZY` | XZY Euler | 2 | XZY Rotation Order - prone to Gimbal Lock |
| `YXZ` | YXZ Euler | 3 | YXZ Rotation Order - prone to Gimbal Lock |
| `YZX` | YZX Euler | 4 | YZX Rotation Order - prone to Gimbal Lock |
| `ZXY` | ZXY Euler | 5 | ZXY Rotation Order - prone to Gimbal Lock |
| `ZYX` | ZYX Euler | 6 | ZYX Rotation Order - prone to Gimbal Lock |
| `AXIS_ANGLE` | Axis Angle | -1 | Axis Angle (W+XYZ), defines a rotation around some axis defined by 3D-Vector |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.pose.html#bpy.ops.pose.rotation_mode_set). Individual endpoint not verified.
