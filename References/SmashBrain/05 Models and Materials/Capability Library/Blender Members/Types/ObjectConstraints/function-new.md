---
title: "bpy.types.ObjectConstraints.new (function)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "function"
symbol_key: "ObjectConstraints:function:new"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "c43708b03ae2f29cc1ad9b452c189ca50df1dc92a2a6b477d0f7826f9fa83b4b"
source_json_path: "types.ObjectConstraints.own_functions[0]"
---

# bpy.types.ObjectConstraints.new (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ObjectConstraints.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a new constraint to this object

## Function metadata

- `identifier`: `"new"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. type — input

> Constraint type to add

- `identifier`: `"type"`
- `name`: `""`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"CHILD_OF"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| CAMERA\_SOLVER | Camera Solver |  | 27 |
| FOLLOW\_TRACK | Follow Track |  | 26 |
| OBJECT\_SOLVER | Object Solver |  | 28 |
| COPY\_LOCATION | Copy Location | Copy the location of a target (with an optional offset), so that they move together | 9 |
| COPY\_ROTATION | Copy Rotation | Copy the rotation of a target (with an optional offset), so that they rotate together | 8 |
| COPY\_SCALE | Copy Scale | Copy the scale factors of a target (with an optional offset), so that they are scaled by the same amount | 10 |
| COPY\_TRANSFORMS | Copy Transforms | Copy all the transformations of a target, so that they move together | 23 |
| LIMIT\_DISTANCE | Limit Distance | Restrict movements to within a certain distance of a target (at the time of constraint evaluation only) | 14 |
| LIMIT\_LOCATION | Limit Location | Restrict movement along each axis within given ranges | 6 |
| LIMIT\_ROTATION | Limit Rotation | Restrict rotation along each axis within given ranges | 5 |
| LIMIT\_SCALE | Limit Scale | Restrict scaling along each axis with given ranges | 7 |
| MAINTAIN\_VOLUME | Maintain Volume | Compensate for scaling one axis by applying suitable scaling to the other two axes | 24 |
| TRANSFORM | Transformation | Use one transform property from target to control another (or same) property on owner | 19 |
| TRANSFORM\_CACHE | Transform Cache | Look up the transformation matrix from an external file | 29 |
| CLAMP\_TO | Clamp To | Restrict movements to lie along a curve by remapping location along curve's longest axis | 18 |
| DAMPED\_TRACK | Damped Track | Point towards a target by performing the smallest rotation necessary | 21 |
| IK | Inverse Kinematics | Control a chain of bones by specifying the endpoint target (Bones only) | 3 |
| LOCKED\_TRACK | Locked Track | Rotate around the specified ('locked') axis to point towards a target | 13 |
| SPLINE\_IK | Spline IK | Align chain of bones along a curve (Bones only) | 22 |
| STRETCH\_TO | Stretch To | Stretch along Y-Axis to point towards a target | 15 |
| TRACK\_TO | Track To | Legacy tracking constraint prone to twisting artifacts | 2 |
| ACTION | Action | Use transform property of target to look up pose for owner from an Action | 12 |
| ARMATURE | Armature | Apply weight-blended transformation from multiple bones like the Armature modifier | 30 |
| CHILD\_OF | Child Of | Make target the 'detachable' parent of owner | 1 |
| FLOOR | Floor | Use position (and optionally rotation) of target to define a 'wall' or 'floor' that the owner cannot cross | 16 |
| FOLLOW\_PATH | Follow Path | Use to animate an object/bone following a path | 4 |
| PIVOT | Pivot | Change pivot point for transforms (buggy) | 25 |
| SHRINKWRAP | Shrinkwrap | Restrict movements to surface of target mesh | 20 |

### 2. constraint — output

> New constraint

- `identifier`: `"constraint"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Constraint"`
- `srna`: `null`

## Recorded type relationships

- [constraint.fixed\_type → Constraint](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Constraint.md) · [documented own members](../Constraint/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `c43708b03ae2f29cc1ad9b452c189ca50df1dc92a2a6b477d0f7826f9fa83b4b`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_object.cc:2392](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_object.cc#L2392) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_object.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
