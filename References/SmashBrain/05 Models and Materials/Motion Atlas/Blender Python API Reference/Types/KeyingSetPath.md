---
title: "bpy.types.KeyingSetPath"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.KeyingSetPath.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.KeyingSetPath

[Archive index](../INDEX.md) · [Subject route](../Subjects/Animation%20and%20Rigging.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [KeyingSetPath](https://docs.blender.org/api/4.4/bpy.types.KeyingSetPath.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `KeyingSetPath`
- Python name exposed in `bpy.types`: `KeyingSetPath`
- RNA display name: Keying Set Path

Path to a setting for use in a Keying Set

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_animation.cc:1272](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_animation.cc#L1272) · [preserved source](../Sources/source/blender/makesrna/intern/rna_animation.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property id

ID-Block that keyframes for Keying Set should be added to (for Absolute Keying Sets only)

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ID](ID.md)

### property id_type

Type of ID-block that can be used

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"OBJECT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTION` | Action |  | 17217 |
| `ARMATURE` | Armature |  | 21057 |
| `BRUSH` | Brush |  | 21058 |
| `CACHEFILE` | Cache File |  | 17987 |
| `CAMERA` | Camera |  | 16707 |
| `COLLECTION` | Collection |  | 21063 |
| `CURVE` | Curve |  | 21827 |
| `CURVES` | Curves |  | 22083 |
| `FONT` | Font |  | 18006 |
| `GREASEPENCIL` | Grease Pencil |  | 17479 |
| `GREASEPENCIL_V3` | Grease Pencil v3 |  | 20551 |
| `IMAGE` | Image |  | 19785 |
| `KEY` | Key |  | 17739 |
| `LATTICE` | Lattice |  | 21580 |
| `LIBRARY` | Library |  | 18764 |
| `LIGHT` | Light |  | 16716 |
| `LIGHT_PROBE` | Light Probe |  | 20556 |
| `LINESTYLE` | Line Style |  | 21324 |
| `MASK` | Mask |  | 21325 |
| `MATERIAL` | Material |  | 16717 |
| `MESH` | Mesh |  | 17741 |
| `META` | Metaball |  | 16973 |
| `MOVIECLIP` | Movie Clip |  | 17229 |
| `NODETREE` | Node Tree |  | 21582 |
| `OBJECT` | Object |  | 16975 |
| `PAINTCURVE` | Paint Curve |  | 17232 |
| `PALETTE` | Palette |  | 19536 |
| `PARTICLE` | Particle |  | 16720 |
| `POINTCLOUD` | Point Cloud |  | 21584 |
| `SCENE` | Scene |  | 17235 |
| `SCREEN` | Screen |  | 21075 |
| `SOUND` | Sound |  | 20307 |
| `SPEAKER` | Speaker |  | 19283 |
| `TEXT` | Text |  | 22612 |
| `TEXTURE` | Texture |  | 17748 |
| `VOLUME` | Volume |  | 20310 |
| `WINDOWMANAGER` | Window Manager |  | 19799 |
| `WORKSPACE` | Workspace |  | 21335 |
| `WORLD` | World |  | 20311 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property group

Name of Action Group to assign setting(s) for this path to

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

### property group_method

Method used to define which Group-name to use

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NAMED"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NAMED` | Named Group |  | 0 |
| `NONE` | None |  | 1 |
| `KEYINGSET` | Keying Set Name |  | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property data_path

Path to property setting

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

### property array_index

Index to the specific setting if applicable

- `type`: `"INT"`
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
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `-10000`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property use_entire_array

When an 'array/vector' type is chosen (Location, Rotation, Color, etc.), entire array is to be used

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

### property use_insertkey_override_needed

Override default setting to only insert keyframes where they're needed in the relevant F-Curves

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

### property use_insertkey_override_visual

Override default setting to insert keyframes based on 'visual transforms'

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

### property use_insertkey_needed

Only insert keyframes where they're needed in the relevant F-Curves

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

### property use_insertkey_visual

Insert keyframes based on 'visual transforms'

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

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [KeyingSet](KeyingSet.md) — property `paths`.
- [KeyingSetPaths](KeyingSetPaths.md) — property `active`.
- [KeyingSetPaths](KeyingSetPaths.md) — function `add`.
- [KeyingSetPaths](KeyingSetPaths.md) — function `remove`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of KeyingSetPath](../../../Capability%20Library/Blender%20Members/Types/KeyingSetPath/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
