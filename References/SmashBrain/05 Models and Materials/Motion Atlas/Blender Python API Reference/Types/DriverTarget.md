---
title: "bpy.types.DriverTarget"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.DriverTarget.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.DriverTarget

[Archive index](../INDEX.md) · [Subject route](../Subjects/Animation%20and%20Rigging.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [DriverTarget](https://docs.blender.org/api/4.4/bpy.types.DriverTarget.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `DriverTarget`
- Python name exposed in `bpy.types`: `DriverTarget`
- RNA display name: Driver Target

Source of input values for driver variables

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_fcurve.cc:1936](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_fcurve.cc#L1936) · [preserved source](../Sources/source/blender/makesrna/intern/rna_fcurve.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property id

ID-block that the specific property used can be found from (id_type property must be set first)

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

### property data_path

RNA Path (from ID-block) to property used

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

### property bone_target

Name of PoseBone to use as target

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

### property transform_type

Driver variable type

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"LOC_X"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `LOC_X` | X Location |  | 0 |
| `LOC_Y` | Y Location |  | 1 |
| `LOC_Z` | Z Location |  | 2 |
| `ROT_X` | X Rotation |  | 3 |
| `ROT_Y` | Y Rotation |  | 4 |
| `ROT_Z` | Z Rotation |  | 5 |
| `ROT_W` | W Rotation |  | 10 |
| `SCALE_X` | X Scale |  | 6 |
| `SCALE_Y` | Y Scale |  | 7 |
| `SCALE_Z` | Z Scale |  | 8 |
| `SCALE_AVG` | Average Scale |  | 9 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property rotation_mode

Mode for calculating rotation channel values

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
| `AUTO` | Auto Euler | Euler using the rotation order of the target | 0 |
| `XYZ` | XYZ Euler | Euler using the XYZ rotation order | 1 |
| `XZY` | XZY Euler | Euler using the XZY rotation order | 2 |
| `YXZ` | YXZ Euler | Euler using the YXZ rotation order | 3 |
| `YZX` | YZX Euler | Euler using the YZX rotation order | 4 |
| `ZXY` | ZXY Euler | Euler using the ZXY rotation order | 5 |
| `ZYX` | ZYX Euler | Euler using the ZYX rotation order | 6 |
| `QUATERNION` | Quaternion | Quaternion rotation | 7 |
| `SWING_TWIST_X` | Swing and X Twist | Decompose into a swing rotation to aim the X axis, followed by twist around it | 8 |
| `SWING_TWIST_Y` | Swing and Y Twist | Decompose into a swing rotation to aim the Y axis, followed by twist around it | 9 |
| `SWING_TWIST_Z` | Swing and Z Twist | Decompose into a swing rotation to aim the Z axis, followed by twist around it | 10 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property transform_space

Space in which transforms are used

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"WORLD_SPACE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `WORLD_SPACE` | World Space | Transforms include effects of parenting/restpose and constraints | 0 |
| `TRANSFORM_SPACE` | Transform Space | Transforms don't include parenting/restpose or constraints | 4 |
| `LOCAL_SPACE` | Local Space | Transforms include effects of constraints but not parenting/restpose | 12 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property context_property

Type of a context-dependent data-block to access property from

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ACTIVE_SCENE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTIVE_SCENE` | Active Scene | Currently evaluating scene | 0 |
| `ACTIVE_VIEW_LAYER` | Active View Layer | Currently evaluating view layer | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_fallback_value

Use the fallback value if the data path can't be resolved, instead of failing to evaluate the driver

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

### property fallback_value

The value to use if the data path can't be resolved

- `type`: `"FLOAT"`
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
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property is_fallback_used

Indicates that the most recent variable evaluation used the fallback value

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

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [DriverVariable](DriverVariable.md) — property `targets`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of DriverTarget](../../../Capability%20Library/Blender%20Members/Types/DriverTarget/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
