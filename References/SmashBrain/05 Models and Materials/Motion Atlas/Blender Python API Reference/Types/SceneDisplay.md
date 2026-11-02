---
title: "bpy.types.SceneDisplay"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.SceneDisplay.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.SceneDisplay

[Archive index](../INDEX.md) · [Subject route](../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [SceneDisplay](https://docs.blender.org/api/4.4/bpy.types.SceneDisplay.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `SceneDisplay`
- Python name exposed in `bpy.types`: `SceneDisplay`
- RNA display name: Scene Display

Scene display settings for 3D viewport

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_scene.cc:7794](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L7794) · [preserved source](../Sources/source/blender/makesrna/intern/rna_scene.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property light_direction

Direction of the light for shadows and highlights

- `type`: `"FLOAT"`
- `subtype`: `"DIRECTION"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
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
- `default_array`: `[0.5773502588272095, 0.5773502588272095, 0.5773502588272095]`

### property shadow_shift

Shadow termination angle

- `type`: `"FLOAT"`
- `subtype`: `"ANGLE"`
- `unit`: `"ROTATION"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `1.0`
- `precision`: `2`
- `default`: `0.10000000149011612`
- `default_array`: `[]`

### property shadow_focus

Shadow factor hardness

- `type`: `"FLOAT"`
- `subtype`: `"FACTOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `1.0`
- `precision`: `2`
- `default`: `0.0`
- `default_array`: `[]`

### property matcap_ssao_distance

Distance of object that contribute to the Cavity/Edge effect

- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `unit`: `"LENGTH"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `100000.0`
- `soft_min`: `0.0`
- `soft_max`: `100.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.20000000298023224`
- `default_array`: `[]`

### property matcap_ssao_attenuation

Attenuation constant

- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `1.0`
- `hard_max`: `100000.0`
- `soft_min`: `1.0`
- `soft_max`: `100.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[]`

### property matcap_ssao_samples

Number of samples

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `1`
- `hard_max`: `500`
- `soft_min`: `1`
- `soft_max`: `500`
- `step`: `1`
- `default`: `16`
- `default_array`: `[]`

### property render_aa

Method of anti-aliasing when rendering final image

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"8"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `OFF` | No Anti-Aliasing | Scene will be rendering without any anti-aliasing | 0 |
| `FXAA` | Single Pass Anti-Aliasing | Scene will be rendered using a single pass anti-aliasing method (FXAA) | 1 |
| `5` | 5 Samples | Scene will be rendered using 5 anti-aliasing samples | 5 |
| `8` | 8 Samples | Scene will be rendered using 8 anti-aliasing samples | 8 |
| `11` | 11 Samples | Scene will be rendered using 11 anti-aliasing samples | 11 |
| `16` | 16 Samples | Scene will be rendered using 16 anti-aliasing samples | 16 |
| `32` | 32 Samples | Scene will be rendered using 32 anti-aliasing samples | 32 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property viewport_aa

Method of anti-aliasing when rendering 3d viewport

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"FXAA"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `OFF` | No Anti-Aliasing | Scene will be rendering without any anti-aliasing | 0 |
| `FXAA` | Single Pass Anti-Aliasing | Scene will be rendered using a single pass anti-aliasing method (FXAA) | 1 |
| `5` | 5 Samples | Scene will be rendered using 5 anti-aliasing samples | 5 |
| `8` | 8 Samples | Scene will be rendered using 8 anti-aliasing samples | 8 |
| `11` | 11 Samples | Scene will be rendered using 11 anti-aliasing samples | 11 |
| `16` | 16 Samples | Scene will be rendered using 16 anti-aliasing samples | 16 |
| `32` | 32 Samples | Scene will be rendered using 32 anti-aliasing samples | 32 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property shading

Shading settings for OpenGL render engine

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [View3DShading](View3DShading.md)

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [Scene](Scene.md) — property `display`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of SceneDisplay](../../../Capability%20Library/Blender%20Members/Types/SceneDisplay/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
