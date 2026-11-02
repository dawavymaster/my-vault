---
title: "bpy.types.ObjectConstraints"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.ObjectConstraints.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.ObjectConstraints

[Archive index](../INDEX.md) · [Subject route](../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [ObjectConstraints](https://docs.blender.org/api/4.4/bpy.types.ObjectConstraints.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `ObjectConstraints`
- Python name exposed in `bpy.types`: `ObjectConstraints`
- RNA display name: Object Constraints

Collection of object constraints

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_object.cc:2392](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_object.cc#L2392) · [preserved source](../Sources/source/blender/makesrna/intern/rna_object.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property active

Active Object constraint

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Constraint](Constraint.md)

## Functions defined at this RNA level


### function new

Add a new constraint to this object

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter type

Constraint type to add

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"CHILD_OF"`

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

#### parameter constraint

New constraint

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Constraint](Constraint.md)

### function remove

Remove a constraint from this object

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter constraint

Removed constraint

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Constraint](Constraint.md)

### function clear

Remove all constraint from this object

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

### function move

Move a constraint to a different position

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter from_index

Index to move

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `-1`
- `default_array`: `[]`

#### parameter to_index

Target index

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `-1`
- `default_array`: `[]`

### function copy

Add a new constraint that is a copy of the given one

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter constraint

Constraint to copy - may belong to a different object

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Constraint](Constraint.md)

#### parameter new_constraint

New constraint

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Constraint](Constraint.md)

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [Object](Object.md) — property container/interface `constraints`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of ObjectConstraints](../../../Capability%20Library/Blender%20Members/Types/ObjectConstraints/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
