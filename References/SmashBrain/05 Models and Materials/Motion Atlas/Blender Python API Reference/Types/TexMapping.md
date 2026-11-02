---
title: "bpy.types.TexMapping"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.TexMapping.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.TexMapping

[Archive index](../INDEX.md) · [Subject route](../Subjects/Materials%20Images%20and%20Textures.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [TexMapping](https://docs.blender.org/api/4.4/bpy.types.TexMapping.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `TexMapping`
- Python name exposed in `bpy.types`: `TexMapping`
- RNA display name: Texture Mapping

Texture coordinate mapping settings

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_texture.cc:484](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_texture.cc#L484) · [preserved source](../Sources/source/blender/makesrna/intern/rna_texture.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property vector_type

Type of vector that the mapping transforms

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"POINT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `POINT` | Point | Transform a point | 0 |
| `TEXTURE` | Texture | Transform a texture by inverse mapping the texture coordinate | 1 |
| `VECTOR` | Vector | Transform a direction vector (Location is ignored) | 2 |
| `NORMAL` | Normal | Transform a unit normal vector (Location is ignored) | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property translation

_No description is exposed for this field in this RNA snapshot._

- `type`: `"FLOAT"`
- `subtype`: `"TRANSLATION"`
- `unit`: `"LENGTH"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-3.4028234663852886e+38`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `1.0`
- `precision`: `5`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0]`

### property rotation

_No description is exposed for this field in this RNA snapshot._

- `type`: `"FLOAT"`
- `subtype`: `"EULER"`
- `unit`: `"ROTATION"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-3.4028234663852886e+38`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `100.0`
- `precision`: `5`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0]`

### property scale

_No description is exposed for this field in this RNA snapshot._

- `type`: `"FLOAT"`
- `subtype`: `"XYZ"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0]`

### property min

Minimum value for clipping

- `type`: `"FLOAT"`
- `subtype`: `"XYZ"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0]`

### property max

Maximum value for clipping

- `type`: `"FLOAT"`
- `subtype`: `"XYZ"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0]`

### property use_min

Whether to use minimum clipping value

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

### property use_max

Whether to use maximum clipping value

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

### property mapping_x

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | None |  | 0 |
| `X` | X |  | 1 |
| `Y` | Y |  | 2 |
| `Z` | Z |  | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property mapping_y

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | None |  | 0 |
| `X` | X |  | 1 |
| `Y` | Y |  | 2 |
| `Z` | Z |  | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property mapping_z

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | None |  | 0 |
| `X` | X |  | 1 |
| `Y` | Y |  | 2 |
| `Z` | Z |  | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property mapping

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"FLAT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `FLAT` | Flat | Map X and Y coordinates directly | 0 |
| `CUBE` | Cube | Map using the normal vector | 1 |
| `TUBE` | Tube | Map with Z as central axis | 2 |
| `SPHERE` | Sphere | Map with Z as central axis | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [ShaderNodeTexBrick](ShaderNodeTexBrick.md) — property `texture_mapping`.
- [ShaderNodeTexChecker](ShaderNodeTexChecker.md) — property `texture_mapping`.
- [ShaderNodeTexEnvironment](ShaderNodeTexEnvironment.md) — property `texture_mapping`.
- [ShaderNodeTexGabor](ShaderNodeTexGabor.md) — property `texture_mapping`.
- [ShaderNodeTexGradient](ShaderNodeTexGradient.md) — property `texture_mapping`.
- [ShaderNodeTexImage](ShaderNodeTexImage.md) — property `texture_mapping`.
- [ShaderNodeTexMagic](ShaderNodeTexMagic.md) — property `texture_mapping`.
- [ShaderNodeTexNoise](ShaderNodeTexNoise.md) — property `texture_mapping`.
- [ShaderNodeTexSky](ShaderNodeTexSky.md) — property `texture_mapping`.
- [ShaderNodeTexVoronoi](ShaderNodeTexVoronoi.md) — property `texture_mapping`.
- [ShaderNodeTexWave](ShaderNodeTexWave.md) — property `texture_mapping`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of TexMapping](../../../Capability%20Library/Blender%20Members/Types/TexMapping/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
