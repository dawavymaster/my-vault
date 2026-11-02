---
title: "bpy.ops.pose.constraint_add_with_targets"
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

# bpy.ops.pose.constraint_add_with_targets

Related: [pose namespace](../../Namespaces/pose.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add a constraint to the active bone, with target (where applicable) set to the selected Objects/Bones

| Identity | Captured value |
| --- | --- |
| RNA identifier | `POSE_OT_constraint_add_with_targets` |
| Display name | Add Constraint (with Targets) |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

**Unresolved enum default:** not-in-static-enum. The extracted value below is metadata, not a recommended executable argument.

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "" |
| `default_validation` | "not-in-static-enum" |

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
| `CAMERA_SOLVER` | Camera Solver | 27 |  |
| `FOLLOW_TRACK` | Follow Track | 26 |  |
| `OBJECT_SOLVER` | Object Solver | 28 |  |
| `COPY_LOCATION` | Copy Location | 9 | Copy the location of a target (with an optional offset), so that they move together |
| `COPY_ROTATION` | Copy Rotation | 8 | Copy the rotation of a target (with an optional offset), so that they rotate together |
| `COPY_SCALE` | Copy Scale | 10 | Copy the scale factors of a target (with an optional offset), so that they are scaled by the same amount |
| `COPY_TRANSFORMS` | Copy Transforms | 23 | Copy all the transformations of a target, so that they move together |
| `LIMIT_DISTANCE` | Limit Distance | 14 | Restrict movements to within a certain distance of a target (at the time of constraint evaluation only) |
| `LIMIT_LOCATION` | Limit Location | 6 | Restrict movement along each axis within given ranges |
| `LIMIT_ROTATION` | Limit Rotation | 5 | Restrict rotation along each axis within given ranges |
| `LIMIT_SCALE` | Limit Scale | 7 | Restrict scaling along each axis with given ranges |
| `MAINTAIN_VOLUME` | Maintain Volume | 24 | Compensate for scaling one axis by applying suitable scaling to the other two axes |
| `TRANSFORM` | Transformation | 19 | Use one transform property from target to control another (or same) property on owner |
| `TRANSFORM_CACHE` | Transform Cache | 29 | Look up the transformation matrix from an external file |
| `CLAMP_TO` | Clamp To | 18 | Restrict movements to lie along a curve by remapping location along curve's longest axis |
| `DAMPED_TRACK` | Damped Track | 21 | Point towards a target by performing the smallest rotation necessary |
| `IK` | Inverse Kinematics | 3 | Control a chain of bones by specifying the endpoint target (Bones only) |
| `LOCKED_TRACK` | Locked Track | 13 | Rotate around the specified ('locked') axis to point towards a target |
| `SPLINE_IK` | Spline IK | 22 | Align chain of bones along a curve (Bones only) |
| `STRETCH_TO` | Stretch To | 15 | Stretch along Y-Axis to point towards a target |
| `TRACK_TO` | Track To | 2 | Legacy tracking constraint prone to twisting artifacts |
| `ACTION` | Action | 12 | Use transform property of target to look up pose for owner from an Action |
| `ARMATURE` | Armature | 30 | Apply weight-blended transformation from multiple bones like the Armature modifier |
| `CHILD_OF` | Child Of | 1 | Make target the 'detachable' parent of owner |
| `FLOOR` | Floor | 16 | Use position (and optionally rotation) of target to define a 'wall' or 'floor' that the owner cannot cross |
| `FOLLOW_PATH` | Follow Path | 4 | Use to animate an object/bone following a path |
| `PIVOT` | Pivot | 25 | Change pivot point for transforms (buggy) |
| `SHRINKWRAP` | Shrinkwrap | 20 | Restrict movements to surface of target mesh |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.pose.html#bpy.ops.pose.constraint_add_with_targets). Individual endpoint not verified.
