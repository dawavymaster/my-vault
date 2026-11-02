---
title: "bpy.types.ShrinkwrapConstraint"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.ShrinkwrapConstraint.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.ShrinkwrapConstraint

[Archive index](../INDEX.md) · [Subject route](../Subjects/Animation%20and%20Rigging.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [ShrinkwrapConstraint](https://docs.blender.org/api/4.4/bpy.types.ShrinkwrapConstraint.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `ShrinkwrapConstraint`
- Python name exposed in `bpy.types`: `ShrinkwrapConstraint`
- RNA display name: Shrinkwrap Constraint

Create constraint-based shrinkwrap relationship

## Structural relationships

RNA base: [Constraint](Constraint.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_constraint.cc:3071](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_constraint.cc#L3071) · [preserved source](../Sources/source/blender/makesrna/intern/rna_constraint.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property target

Target Mesh object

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

### property shrinkwrap_type

Select type of shrinkwrap algorithm for target position

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NEAREST_SURFACE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NEAREST_SURFACE` | Nearest Surface Point | Shrink the location to the nearest target surface | 0 |
| `PROJECT` | Project | Shrink the location to the nearest target surface along a given axis | 1 |
| `NEAREST_VERTEX` | Nearest Vertex | Shrink the location to the nearest target vertex | 2 |
| `TARGET_PROJECT` | Target Normal Project | Shrink the location to the nearest target surface along the interpolated vertex normals of the target | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property wrap_mode

Select how to constrain the object to the target surface

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ON_SURFACE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ON_SURFACE` | On Surface | The point is constrained to the surface of the target object, with distance offset towards the original point location | 0 |
| `INSIDE` | Inside | The point is constrained to be inside the target object | 1 |
| `OUTSIDE` | Outside | The point is constrained to be outside the target object | 2 |
| `OUTSIDE_SURFACE` | Outside Surface | The point is constrained to the surface of the target object, with distance offset always to the outside, towards or away from the original location | 3 |
| `ABOVE_SURFACE` | Above Surface | The point is constrained to the surface of the target object, with distance offset applied exactly along the target normal | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property distance

Distance to Target

- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `unit`: `"LENGTH"`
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
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `100.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property project_axis

Axis constrain to

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"POS_X"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `POS_X` | +X |  | 0 |
| `POS_Y` | +Y |  | 1 |
| `POS_Z` | +Z |  | 2 |
| `NEG_X` | -X |  | 3 |
| `NEG_Y` | -Y |  | 4 |
| `NEG_Z` | -Z |  | 5 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property project_axis_space

Space for the projection axis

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

### property project_limit

Limit the distance used for projection (zero disables)

- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `unit`: `"LENGTH"`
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
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `100.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property use_project_opposite

Project in both specified and opposite directions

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

### property cull_face

Stop vertices from projecting to a face on the target when facing towards/away

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"OFF"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `OFF` | Off | No culling | 0 |
| `FRONT` | Front | No projection when in front of the face | 8 |
| `BACK` | Back | No projection when behind the face | 16 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_invert_cull

When projecting in the opposite direction invert the face cull mode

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

### property use_track_normal

Align the specified axis to the surface normal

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

### property track_axis

Axis that is aligned to the normal

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"TRACK_X"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `TRACK_X` | X |  | 0 |
| `TRACK_Y` | Y |  | 1 |
| `TRACK_Z` | Z |  | 2 |
| `TRACK_NEGATIVE_X` | -X |  | 3 |
| `TRACK_NEGATIVE_Y` | -Y |  | 4 |
| `TRACK_NEGATIVE_Z` | -Z |  | 5 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [Constraint](Constraint.md): `active`, `enabled`, `error_location`, `error_rotation`, `influence`, `is_override_data`, `is_valid`, `mute`, `name`, `owner_space`, `show_expanded`, `space_object`, `space_subtarget`, `target_space`, `type`.
No inherited functions are exposed in this snapshot.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of ShrinkwrapConstraint](../../../Capability%20Library/Blender%20Members/Types/ShrinkwrapConstraint/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
