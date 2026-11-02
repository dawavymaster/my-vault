---
title: "bpy.types.Constraint"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.Constraint.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.Constraint

[Archive index](../INDEX.md) · [Subject route](../Subjects/Animation%20and%20Rigging.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [Constraint](https://docs.blender.org/api/4.4/bpy.types.Constraint.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `Constraint`
- Python name exposed in `bpy.types`: `Constraint`
- RNA display name: Constraint

Constraint modifying the transformation of objects and bones

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Archived immediate RNA subclasses: [ActionConstraint](ActionConstraint.md), [ArmatureConstraint](ArmatureConstraint.md), [CameraSolverConstraint](CameraSolverConstraint.md), [ChildOfConstraint](ChildOfConstraint.md), [ClampToConstraint](ClampToConstraint.md), [CopyLocationConstraint](CopyLocationConstraint.md), [CopyRotationConstraint](CopyRotationConstraint.md), [CopyScaleConstraint](CopyScaleConstraint.md), [CopyTransformsConstraint](CopyTransformsConstraint.md), [DampedTrackConstraint](DampedTrackConstraint.md), [FloorConstraint](FloorConstraint.md), [FollowPathConstraint](FollowPathConstraint.md), [FollowTrackConstraint](FollowTrackConstraint.md), [KinematicConstraint](KinematicConstraint.md), [LimitDistanceConstraint](LimitDistanceConstraint.md), [LimitLocationConstraint](LimitLocationConstraint.md), [LimitRotationConstraint](LimitRotationConstraint.md), [LimitScaleConstraint](LimitScaleConstraint.md), [LockedTrackConstraint](LockedTrackConstraint.md), [MaintainVolumeConstraint](MaintainVolumeConstraint.md), [ObjectSolverConstraint](ObjectSolverConstraint.md), [PivotConstraint](PivotConstraint.md), [PythonConstraint](PythonConstraint.md), [ShrinkwrapConstraint](ShrinkwrapConstraint.md), [SplineIKConstraint](SplineIKConstraint.md), [StretchToConstraint](StretchToConstraint.md), [TrackToConstraint](TrackToConstraint.md), [TransformCacheConstraint](TransformCacheConstraint.md), [TransformConstraint](TransformConstraint.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_constraint.cc:3675](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_constraint.cc#L3675) · [preserved source](../Sources/source/blender/makesrna/intern/rna_constraint.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property name

Constraint name

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### property type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"CAMERA_SOLVER"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `CAMERA_SOLVER` | Camera Solver |  | 27 |
| `FOLLOW_TRACK` | Follow Track |  | 26 |
| `OBJECT_SOLVER` | Object Solver |  | 28 |
| `COPY_LOCATION` | Copy Location | Copy the location of a target (with an optional offset), so that they move together | 9 |
| `COPY_ROTATION` | Copy Rotation | Copy the rotation of a target (with an optional offset), so that they rotate together | 8 |
| `COPY_SCALE` | Copy Scale | Copy the scale factors of a target (with an optional offset), so that they are scaled by the same amount | 10 |
| `COPY_TRANSFORMS` | Copy Transforms | Copy all the transformations of a target, so that they move together | 23 |
| `LIMIT_DISTANCE` | Limit Distance | Restrict movements to within a certain distance of a target (at the time of constraint evaluation only) | 14 |
| `LIMIT_LOCATION` | Limit Location | Restrict movement along each axis within given ranges | 6 |
| `LIMIT_ROTATION` | Limit Rotation | Restrict rotation along each axis within given ranges | 5 |
| `LIMIT_SCALE` | Limit Scale | Restrict scaling along each axis with given ranges | 7 |
| `MAINTAIN_VOLUME` | Maintain Volume | Compensate for scaling one axis by applying suitable scaling to the other two axes | 24 |
| `TRANSFORM` | Transformation | Use one transform property from target to control another (or same) property on owner | 19 |
| `TRANSFORM_CACHE` | Transform Cache | Look up the transformation matrix from an external file | 29 |
| `CLAMP_TO` | Clamp To | Restrict movements to lie along a curve by remapping location along curve's longest axis | 18 |
| `DAMPED_TRACK` | Damped Track | Point towards a target by performing the smallest rotation necessary | 21 |
| `IK` | Inverse Kinematics | Control a chain of bones by specifying the endpoint target (Bones only) | 3 |
| `LOCKED_TRACK` | Locked Track | Rotate around the specified ('locked') axis to point towards a target | 13 |
| `SPLINE_IK` | Spline IK | Align chain of bones along a curve (Bones only) | 22 |
| `STRETCH_TO` | Stretch To | Stretch along Y-Axis to point towards a target | 15 |
| `TRACK_TO` | Track To | Legacy tracking constraint prone to twisting artifacts | 2 |
| `ACTION` | Action | Use transform property of target to look up pose for owner from an Action | 12 |
| `ARMATURE` | Armature | Apply weight-blended transformation from multiple bones like the Armature modifier | 30 |
| `CHILD_OF` | Child Of | Make target the 'detachable' parent of owner | 1 |
| `FLOOR` | Floor | Use position (and optionally rotation) of target to define a 'wall' or 'floor' that the owner cannot cross | 16 |
| `FOLLOW_PATH` | Follow Path | Use to animate an object/bone following a path | 4 |
| `PIVOT` | Pivot | Change pivot point for transforms (buggy) | 25 |
| `SHRINKWRAP` | Shrinkwrap | Restrict movements to surface of target mesh | 20 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property is_override_data

In a local override object, whether this constraint comes from the linked reference object, or is local to the override

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property owner_space

Space that owner is evaluated in

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"WORLD"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `WORLD` | World Space | The constraint is applied relative to the world coordinate system | 0 |
| `CUSTOM` | Custom Space | The constraint is applied in local space of a custom object/bone/vertex group | 5 |
| `POSE` | Pose Space | The constraint is applied in Pose Space, the object transformation is ignored | 2 |
| `LOCAL_WITH_PARENT` | Local With Parent | The constraint is applied relative to the rest pose local coordinate system of the bone, thus including the parent-induced transformation | 3 |
| `LOCAL` | Local Space | The constraint is applied relative to the local coordinate system of the object | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property target_space

Space that target is evaluated in

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"WORLD"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `WORLD` | World Space | The transformation of the target is evaluated relative to the world coordinate system | 0 |
| `CUSTOM` | Custom Space | The transformation of the target is evaluated relative to a custom object/bone/vertex group | 5 |
| `POSE` | Pose Space | The transformation of the target is only evaluated in the Pose Space, the target armature object transformation is ignored | 2 |
| `LOCAL_WITH_PARENT` | Local With Parent | The transformation of the target bone is evaluated relative to its rest pose local coordinate system, thus including the parent-induced transformation | 3 |
| `LOCAL` | Local Space | The transformation of the target is evaluated relative to its local coordinate system | 1 |
| `LOCAL_OWNER_ORIENT` | Local Space (Owner Orientation) | The transformation of the target bone is evaluated relative to its local coordinate system, followed by a correction for the difference in target and owner rest pose orientations. When applied as local transform to the owner produces the same global motion as the target if the parents are still in rest pose. | 6 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property space_object

Object for Custom Space

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Object](Object.md)

### property space_subtarget

Armature bone, mesh or lattice vertex group, ...

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### property mute

Enable/Disable Constraint

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property enabled

Use the results of this constraint

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property show_expanded

Constraint's panel is expanded in UI

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property is_valid

Constraint has valid settings and can be evaluated

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property active

Constraint is the one being edited

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property influence

Amount of influence constraint will have on the final solution

- `type`: `"FLOAT"`
- `subtype`: `"FACTOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property error_location

Amount of residual error in Blender space unit for constraints that work on position

- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property error_rotation

Amount of residual error in radians for constraints that work on orientation

- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [Object](Object.md) — property `constraints`.
- [ObjectConstraints](ObjectConstraints.md) — property `active`.
- [ObjectConstraints](ObjectConstraints.md) — function `copy`.
- [ObjectConstraints](ObjectConstraints.md) — function `new`.
- [ObjectConstraints](ObjectConstraints.md) — function `remove`.
- [Panel](Panel.md) — property `custom_data`.
- [PoseBone](PoseBone.md) — property `constraints`.
- [PoseBoneConstraints](PoseBoneConstraints.md) — property `active`.
- [PoseBoneConstraints](PoseBoneConstraints.md) — function `copy`.
- [PoseBoneConstraints](PoseBoneConstraints.md) — function `new`.
- [PoseBoneConstraints](PoseBoneConstraints.md) — function `remove`.
- [UILayout](UILayout.md) — function `template_constraint_header`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of Constraint](../../../Capability%20Library/Blender%20Members/Types/Constraint/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
