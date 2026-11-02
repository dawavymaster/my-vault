---
title: "bpy.types.VoronoiTexture"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.VoronoiTexture.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.VoronoiTexture

[Archive index](../INDEX.md) · [Subject route](../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [VoronoiTexture](https://docs.blender.org/api/4.4/bpy.types.VoronoiTexture.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `VoronoiTexture`
- Python name exposed in `bpy.types`: `VoronoiTexture`
- RNA display name: Voronoi

Procedural voronoi texture

## Structural relationships

RNA base: [Texture](Texture.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_texture.cc:1438](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_texture.cc#L1438) · [preserved source](../Sources/source/blender/makesrna/intern/rna_texture.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property weight_1

Voronoi feature weight 1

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
- `hard_min`: `-2.0`
- `hard_max`: `2.0`
- `soft_min`: `-2.0`
- `soft_max`: `2.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[]`

### property weight_2

Voronoi feature weight 2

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
- `hard_min`: `-2.0`
- `hard_max`: `2.0`
- `soft_min`: `-2.0`
- `soft_max`: `2.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property weight_3

Voronoi feature weight 3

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
- `hard_min`: `-2.0`
- `hard_max`: `2.0`
- `soft_min`: `-2.0`
- `soft_max`: `2.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property weight_4

Voronoi feature weight 4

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
- `hard_min`: `-2.0`
- `hard_max`: `2.0`
- `soft_min`: `-2.0`
- `soft_max`: `2.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property minkovsky_exponent

Minkowski exponent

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
- `hard_min`: `0.009999999776482582`
- `hard_max`: `10.0`
- `soft_min`: `0.009999999776482582`
- `soft_max`: `10.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `2.5`
- `default_array`: `[]`

### property distance_metric

Algorithm used to calculate distance of sample points to feature points

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"DISTANCE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `DISTANCE` | Actual Distance | sqrt(x*x+y*y+z*z) | 0 |
| `DISTANCE_SQUARED` | Distance Squared | (x*x+y*y+z*z) | 1 |
| `MANHATTAN` | Manhattan | The length of the distance in axial directions | 2 |
| `CHEBYCHEV` | Chebychev | The length of the longest Axial journey | 3 |
| `MINKOVSKY_HALF` | Minkowski 1/2 | Set Minkowski variable to 0.5 | 4 |
| `MINKOVSKY_FOUR` | Minkowski 4 | Set Minkowski variable to 4 | 5 |
| `MINKOVSKY` | Minkowski | Use the Minkowski function to calculate distance (exponent value determines the shape of the boundaries) | 6 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property color_mode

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
- `default`: `"INTENSITY"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `INTENSITY` | Intensity | Only calculate intensity | 0 |
| `POSITION` | Position | Color cells by position | 1 |
| `POSITION_OUTLINE` | Position and Outline | Use position plus an outline based on F2-F1 | 2 |
| `POSITION_OUTLINE_INTENSITY` | Position, Outline, and Intensity | Multiply position and outline by intensity | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property noise_intensity

Scales the intensity of the noise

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
- `hard_min`: `0.009999999776482582`
- `hard_max`: `10.0`
- `soft_min`: `0.009999999776482582`
- `soft_max`: `10.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[]`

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

[Documented own members of VoronoiTexture](../../../Capability%20Library/Blender%20Members/Types/VoronoiTexture/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
