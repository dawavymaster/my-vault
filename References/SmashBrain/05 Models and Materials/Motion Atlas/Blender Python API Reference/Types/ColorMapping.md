---
title: "bpy.types.ColorMapping"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.ColorMapping.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.ColorMapping

[Archive index](../INDEX.md) · [Subject route](../Subjects/Materials%20Images%20and%20Textures.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [ColorMapping](https://docs.blender.org/api/4.4/bpy.types.ColorMapping.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `ColorMapping`
- Python name exposed in `bpy.types`: `ColorMapping`
- RNA display name: Color Mapping

Color mapping settings

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_texture.cc:562](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_texture.cc#L562) · [preserved source](../Sources/source/blender/makesrna/intern/rna_texture.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property use_color_ramp

Toggle color ramp operations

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

### property color_ramp

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `""` **Unmapped RNA value warning; do not treat this as a validated enum.**
- `unit`: `"MASS"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ColorRamp](ColorRamp.md)

### property brightness

Adjust the brightness of the texture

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
- `hard_min`: `0.0`
- `hard_max`: `2.0`
- `soft_min`: `0.0`
- `soft_max`: `2.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property contrast

Adjust the contrast of the texture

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
- `hard_min`: `0.0`
- `hard_max`: `5.0`
- `soft_min`: `0.0`
- `soft_max`: `5.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property saturation

Adjust the saturation of colors in the texture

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
- `hard_min`: `0.0`
- `hard_max`: `2.0`
- `soft_min`: `0.0`
- `soft_max`: `2.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property blend_type

Mode used to mix with texture output color

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"MIX"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `MIX` | Mix |  | 0 |
| `DARKEN` | Darken |  | 5 |
| `MULTIPLY` | Multiply |  | 1 |
| `LIGHTEN` | Lighten |  | 7 |
| `SCREEN` | Screen |  | 8 |
| `ADD` | Add |  | 2 |
| `OVERLAY` | Overlay |  | 9 |
| `SOFT_LIGHT` | Soft Light |  | 15 |
| `LINEAR_LIGHT` | Linear Light |  | 16 |
| `DIFFERENCE` | Difference |  | 6 |
| `SUBTRACT` | Subtract |  | 3 |
| `DIVIDE` | Divide |  | 4 |
| `HUE` | Hue |  | 10 |
| `SATURATION` | Saturation |  | 11 |
| `COLOR` | Color |  | 13 |
| `VALUE` | Value |  | 12 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property blend_color

Blend color to mix with texture output color

- `type`: `"FLOAT"`
- `subtype`: `"COLOR"`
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
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0]`

### property blend_factor

_No description is exposed for this field in this RNA snapshot._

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

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [ShaderNodeTexBrick](ShaderNodeTexBrick.md) — property `color_mapping`.
- [ShaderNodeTexChecker](ShaderNodeTexChecker.md) — property `color_mapping`.
- [ShaderNodeTexEnvironment](ShaderNodeTexEnvironment.md) — property `color_mapping`.
- [ShaderNodeTexGabor](ShaderNodeTexGabor.md) — property `color_mapping`.
- [ShaderNodeTexGradient](ShaderNodeTexGradient.md) — property `color_mapping`.
- [ShaderNodeTexImage](ShaderNodeTexImage.md) — property `color_mapping`.
- [ShaderNodeTexMagic](ShaderNodeTexMagic.md) — property `color_mapping`.
- [ShaderNodeTexNoise](ShaderNodeTexNoise.md) — property `color_mapping`.
- [ShaderNodeTexSky](ShaderNodeTexSky.md) — property `color_mapping`.
- [ShaderNodeTexVoronoi](ShaderNodeTexVoronoi.md) — property `color_mapping`.
- [ShaderNodeTexWave](ShaderNodeTexWave.md) — property `color_mapping`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of ColorMapping](../../../Capability%20Library/Blender%20Members/Types/ColorMapping/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
