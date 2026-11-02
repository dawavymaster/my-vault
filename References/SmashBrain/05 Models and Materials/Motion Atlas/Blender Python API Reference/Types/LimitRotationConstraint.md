---
title: "bpy.types.LimitRotationConstraint"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.LimitRotationConstraint.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.LimitRotationConstraint

[Archive index](../INDEX.md) · [Subject route](../Subjects/Animation%20and%20Rigging.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [LimitRotationConstraint](https://docs.blender.org/api/4.4/bpy.types.LimitRotationConstraint.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `LimitRotationConstraint`
- Python name exposed in `bpy.types`: `LimitRotationConstraint`
- RNA display name: Limit Rotation Constraint

Limit the rotation of the constrained object

## Structural relationships

RNA base: [Constraint](Constraint.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_constraint.cc:2810](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_constraint.cc#L2810) · [preserved source](../Sources/source/blender/makesrna/intern/rna_constraint.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property use_limit_x

Use the minimum X value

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

### property use_limit_y

Use the minimum Y value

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

### property use_limit_z

Use the minimum Z value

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

### property min_x

Lower X angle bound

- `type`: `"FLOAT"`
- `subtype`: `"ANGLE"`
- `unit`: `"ROTATION"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1000.0`
- `hard_max`: `1000.0`
- `soft_min`: `-6.2831854820251465`
- `soft_max`: `6.2831854820251465`
- `step`: `10.0`
- `precision`: `1`
- `default`: `0.0`
- `default_array`: `[]`

### property min_y

Lower Y angle bound

- `type`: `"FLOAT"`
- `subtype`: `"ANGLE"`
- `unit`: `"ROTATION"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1000.0`
- `hard_max`: `1000.0`
- `soft_min`: `-6.2831854820251465`
- `soft_max`: `6.2831854820251465`
- `step`: `10.0`
- `precision`: `1`
- `default`: `0.0`
- `default_array`: `[]`

### property min_z

Lower Z angle bound

- `type`: `"FLOAT"`
- `subtype`: `"ANGLE"`
- `unit`: `"ROTATION"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1000.0`
- `hard_max`: `1000.0`
- `soft_min`: `-6.2831854820251465`
- `soft_max`: `6.2831854820251465`
- `step`: `10.0`
- `precision`: `1`
- `default`: `0.0`
- `default_array`: `[]`

### property max_x

Upper X angle bound

- `type`: `"FLOAT"`
- `subtype`: `"ANGLE"`
- `unit`: `"ROTATION"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1000.0`
- `hard_max`: `1000.0`
- `soft_min`: `-6.2831854820251465`
- `soft_max`: `6.2831854820251465`
- `step`: `10.0`
- `precision`: `1`
- `default`: `0.0`
- `default_array`: `[]`

### property max_y

Upper Y angle bound

- `type`: `"FLOAT"`
- `subtype`: `"ANGLE"`
- `unit`: `"ROTATION"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1000.0`
- `hard_max`: `1000.0`
- `soft_min`: `-6.2831854820251465`
- `soft_max`: `6.2831854820251465`
- `step`: `10.0`
- `precision`: `1`
- `default`: `0.0`
- `default_array`: `[]`

### property max_z

Upper Z angle bound

- `type`: `"FLOAT"`
- `subtype`: `"ANGLE"`
- `unit`: `"ROTATION"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1000.0`
- `hard_max`: `1000.0`
- `soft_min`: `-6.2831854820251465`
- `soft_max`: `6.2831854820251465`
- `step`: `10.0`
- `precision`: `1`
- `default`: `0.0`
- `default_array`: `[]`

### property euler_order

Explicitly specify the euler rotation order

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"AUTO"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `AUTO` | Default | Euler using the default rotation order | 0 |
| `XYZ` | XYZ Euler | Euler using the XYZ rotation order | 1 |
| `XZY` | XZY Euler | Euler using the XZY rotation order | 2 |
| `YXZ` | YXZ Euler | Euler using the YXZ rotation order | 3 |
| `YZX` | YZX Euler | Euler using the YZX rotation order | 4 |
| `ZXY` | ZXY Euler | Euler using the ZXY rotation order | 5 |
| `ZYX` | ZYX Euler | Euler using the ZYX rotation order | 6 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_transform_limit

Transform tools are affected by this constraint as well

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

### property use_legacy_behavior

Use the old semi-broken behavior that doesn't understand that rotations loop around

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

[Documented own members of LimitRotationConstraint](../../../Capability%20Library/Blender%20Members/Types/LimitRotationConstraint/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
