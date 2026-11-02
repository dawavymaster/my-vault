---
title: "bpy.types.MarbleTexture"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.MarbleTexture.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.MarbleTexture

[Archive index](../INDEX.md) · [Subject route](../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [MarbleTexture](https://docs.blender.org/api/4.4/bpy.types.MarbleTexture.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `MarbleTexture`
- Python name exposed in `bpy.types`: `MarbleTexture`
- RNA display name: Marble Texture

Procedural noise texture

## Structural relationships

RNA base: [Texture](Texture.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_texture.cc:955](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_texture.cc#L955) · [preserved source](../Sources/source/blender/makesrna/intern/rna_texture.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property noise_scale

Scaling for noise input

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
- `hard_min`: `9.999999747378752e-05`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `9.999999747378752e-05`
- `soft_max`: `2.0`
- `step`: `1.0`
- `precision`: `2`
- `default`: `0.25`
- `default_array`: `[]`

### property turbulence

Turbulence of the bandnoise and ringnoise types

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
- `hard_min`: `9.999999747378752e-05`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `9.999999747378752e-05`
- `soft_max`: `200.0`
- `step`: `10.0`
- `precision`: `2`
- `default`: `5.0`
- `default_array`: `[]`

### property noise_depth

Depth of the cloud calculation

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
- `hard_min`: `0`
- `hard_max`: `30`
- `soft_min`: `0`
- `soft_max`: `24`
- `step`: `1`
- `default`: `2`
- `default_array`: `[]`

### property noise_type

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
- `default`: `"SOFT_NOISE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `SOFT_NOISE` | Soft | Generate soft noise (smooth transitions) | 0 |
| `HARD_NOISE` | Hard | Generate hard noise (sharp transitions) | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property marble_type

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
- `default`: `"SOFT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `SOFT` | Soft | Use soft marble | 0 |
| `SHARP` | Sharp | Use more clearly defined marble | 1 |
| `SHARPER` | Sharper | Use very clearly defined marble | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property noise_basis

Noise basis used for turbulence

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"BLENDER_ORIGINAL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `BLENDER_ORIGINAL` | Blender Original | Noise algorithm - Blender original: Smooth interpolated noise | 0 |
| `ORIGINAL_PERLIN` | Original Perlin | Noise algorithm - Original Perlin: Smooth interpolated noise | 1 |
| `IMPROVED_PERLIN` | Improved Perlin | Noise algorithm - Improved Perlin: Smooth interpolated noise | 2 |
| `VORONOI_F1` | Voronoi F1 | Noise algorithm - Voronoi F1: Returns distance to the closest feature point | 3 |
| `VORONOI_F2` | Voronoi F2 | Noise algorithm - Voronoi F2: Returns distance to the 2nd closest feature point | 4 |
| `VORONOI_F3` | Voronoi F3 | Noise algorithm - Voronoi F3: Returns distance to the 3rd closest feature point | 5 |
| `VORONOI_F4` | Voronoi F4 | Noise algorithm - Voronoi F4: Returns distance to the 4th closest feature point | 6 |
| `VORONOI_F2_F1` | Voronoi F2-F1 | Noise algorithm - Voronoi F1-F2 | 7 |
| `VORONOI_CRACKLE` | Voronoi Crackle | Noise algorithm - Voronoi Crackle: Voronoi tessellation with sharp edges | 8 |
| `CELL_NOISE` | Cell Noise | Noise algorithm - Cell Noise: Square cell tessellation | 14 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property noise_basis_2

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
- `default`: `"SIN"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `SIN` | Sin | Use a sine wave to produce bands | 0 |
| `SAW` | Saw | Use a saw wave to produce bands | 1 |
| `TRI` | Tri | Use a triangle wave to produce bands | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property nabla

Size of derivative offset used for calculating normal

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
- `hard_min`: `0.0010000000474974513`
- `hard_max`: `0.10000000149011612`
- `soft_min`: `0.0010000000474974513`
- `soft_max`: `0.10000000149011612`
- `step`: `1.0`
- `precision`: `2`
- `default`: `0.02500000037252903`
- `default_array`: `[]`

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [Texture](Texture.md): `animation_data`, `color_ramp`, `contrast`, `factor_blue`, `factor_green`, `factor_red`, `intensity`, `node_tree`, `saturation`, `type`, `use_clamp`, `use_color_ramp`, `use_nodes`, `use_preview_alpha`.
- [ID](ID.md): `asset_data`, `id_type`, `is_editable`, `is_embedded_data`, `is_evaluated`, `is_library_indirect`, `is_missing`, `is_runtime_data`, `library`, `library_weak_reference`, `name`, `name_full`, `original`, `override_library`, `preview`, `session_uid`, `tag`, `use_extra_user`, `use_fake_user`, `users`.

Inherited functions:

- [ID](ID.md): `animation_data_clear`, `animation_data_create`, `asset_clear`, `asset_generate_preview`, `asset_mark`, `copy`, `evaluated_get`, `make_local`, `override_create`, `override_hierarchy_create`, `preview_ensure`, `rename`, `update_tag`, `user_clear`, `user_of_id`, `user_remap`.
- [Texture](Texture.md): `evaluate`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of MarbleTexture](../../../Capability%20Library/Blender%20Members/Types/MarbleTexture/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
