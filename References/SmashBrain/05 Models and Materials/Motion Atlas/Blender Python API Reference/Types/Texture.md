---
title: "bpy.types.Texture"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.Texture.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.Texture

[Archive index](../INDEX.md) · [Subject route](../Subjects/Materials%20Images%20and%20Textures.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [Texture](https://docs.blender.org/api/4.4/bpy.types.Texture.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `Texture`
- Python name exposed in `bpy.types`: `Texture`
- RNA display name: Texture

Texture data-block used by materials, lights, worlds and brushes

## Structural relationships

RNA base: [ID](ID.md).

Archived immediate RNA subclasses: [BlendTexture](BlendTexture.md), [CloudsTexture](CloudsTexture.md), [DistortedNoiseTexture](DistortedNoiseTexture.md), [ImageTexture](ImageTexture.md), [MagicTexture](MagicTexture.md), [MarbleTexture](MarbleTexture.md), [MusgraveTexture](MusgraveTexture.md), [StucciTexture](StucciTexture.md), [VoronoiTexture](VoronoiTexture.md), [WoodTexture](WoodTexture.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_texture.cc:1553](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_texture.cc#L1553) · [preserved source](../Sources/source/blender/makesrna/intern/rna_texture.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property type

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
- `default`: `"IMAGE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | None |  | 0 |
| `BLEND` | Blend | Procedural - create a ramp texture | 5 |
| `CLOUDS` | Clouds | Procedural - create a cloud-like fractal noise texture | 1 |
| `DISTORTED_NOISE` | Distorted Noise | Procedural - noise texture distorted by two noise algorithms | 13 |
| `IMAGE` | Image or Movie | Allow for images or movies to be used as textures | 8 |
| `MAGIC` | Magic | Procedural - color texture based on trigonometric functions | 4 |
| `MARBLE` | Marble | Procedural - marble-like noise texture with wave generated bands | 3 |
| `MUSGRAVE` | Musgrave | Procedural - highly flexible fractal noise texture | 11 |
| `NOISE` | Noise | Procedural - random noise, gives a different result every time, for every frame, for every pixel | 7 |
| `STUCCI` | Stucci | Procedural - create a fractal noise texture | 6 |
| `VORONOI` | Voronoi | Procedural - create cell-like patterns based on Worley noise | 12 |
| `WOOD` | Wood | Procedural - wave generated bands or rings, with optional noise | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_clamp

Set negative texture RGB and intensity values to zero, for some uses like displacement this option can be disabled to get the full range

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

### property use_color_ramp

Map the texture intensity to the color ramp. Note that the alpha value is used for image textures, enable "Calculate Alpha" for images without an alpha channel.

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

### property intensity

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
- `default`: `1.0`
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
- `default`: `1.0`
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
- `default`: `1.0`
- `default_array`: `[]`

### property factor_red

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
- `hard_min`: `0.0`
- `hard_max`: `2.0`
- `soft_min`: `0.0`
- `soft_max`: `2.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[]`

### property factor_green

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
- `hard_min`: `0.0`
- `hard_max`: `2.0`
- `soft_min`: `0.0`
- `soft_max`: `2.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[]`

### property factor_blue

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
- `hard_min`: `0.0`
- `hard_max`: `2.0`
- `soft_min`: `0.0`
- `soft_max`: `2.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[]`

### property use_preview_alpha

Show Alpha in Preview Render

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

### property use_nodes

Make this a node-based texture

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

### property node_tree

Node tree for node-based textures

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [NodeTree](NodeTree.md)

### property animation_data

Animation data for this data-block

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [AnimData](AnimData.md)

## Functions defined at this RNA level


### function evaluate

Evaluate the texture at the a given coordinate and returns the result

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter value

_No description is exposed for this field in this RNA snapshot._

- `type`: `"FLOAT"`
- `subtype`: `"XYZ"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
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
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0]`

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"FLOAT"`
- `subtype`: `"XYZ"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `4`
- `array_dimensions`: `[4, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0, 0.0]`

## Inherited member routes


Inherited properties:

- [ID](ID.md): `asset_data`, `id_type`, `is_editable`, `is_embedded_data`, `is_evaluated`, `is_library_indirect`, `is_missing`, `is_runtime_data`, `library`, `library_weak_reference`, `name`, `name_full`, `original`, `override_library`, `preview`, `session_uid`, `tag`, `use_extra_user`, `use_fake_user`, `users`.

Inherited functions:

- [ID](ID.md): `animation_data_clear`, `animation_data_create`, `asset_clear`, `asset_generate_preview`, `asset_mark`, `copy`, `evaluated_get`, `make_local`, `override_create`, `override_hierarchy_create`, `preview_ensure`, `rename`, `update_tag`, `user_clear`, `user_of_id`, `user_remap`.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [BlendData](BlendData.md) — property `textures`.
- [BlendDataTextures](BlendDataTextures.md) — function `new`.
- [BlendDataTextures](BlendDataTextures.md) — function `remove`.
- [Brush](Brush.md) — property `mask_texture`.
- [Brush](Brush.md) — property `texture`.
- [CompositorNodeTexture](CompositorNodeTexture.md) — property `texture`.
- [DisplaceModifier](DisplaceModifier.md) — property `texture`.
- [DynamicPaintSurface](DynamicPaintSurface.md) — property `init_texture`.
- [FieldSettings](FieldSettings.md) — property `texture`.
- [FluidFlowSettings](FluidFlowSettings.md) — property `noise_texture`.
- [FreestyleLineStyle](FreestyleLineStyle.md) — property `active_texture`.
- [NodeSocketTexture](NodeSocketTexture.md) — property `default_value`.
- [NodeTreeInterfaceSocketTexture](NodeTreeInterfaceSocketTexture.md) — property `default_value`.
- [ParticleSettings](ParticleSettings.md) — property `active_texture`.
- [TextureNodeTexture](TextureNodeTexture.md) — property `texture`.
- [TextureSlot](TextureSlot.md) — property `texture`.
- [VertexWeightEditModifier](VertexWeightEditModifier.md) — property `mask_texture`.
- [VertexWeightMixModifier](VertexWeightMixModifier.md) — property `mask_texture`.
- [VertexWeightProximityModifier](VertexWeightProximityModifier.md) — property `mask_texture`.
- [VolumeDisplaceModifier](VolumeDisplaceModifier.md) — property `texture`.
- [WarpModifier](WarpModifier.md) — property `texture`.
- [WaveModifier](WaveModifier.md) — property `texture`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of Texture](../../../Capability%20Library/Blender%20Members/Types/Texture/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
