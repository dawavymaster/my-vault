---
title: "bpy.types.ShaderNodeTexNoise"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.ShaderNodeTexNoise.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.ShaderNodeTexNoise

[Archive index](../INDEX.md) · [Subject route](../Subjects/Shader%20Nodes.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [ShaderNodeTexNoise](https://docs.blender.org/api/4.4/bpy.types.ShaderNodeTexNoise.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `ShaderNodeTexNoise`
- Python name exposed in `bpy.types`: `ShaderNodeTexNoise`
- RNA display name: Noise Texture

Generate fractal Perlin noise

## Structural relationships

RNA base: [ShaderNode](https://docs.blender.org/api/4.4/bpy.types.ShaderNode.html) (not archived as a standalone type).

No exact literal `RNA_def_struct` declaration was located by the source mapper. The type is verified in the installed RNA snapshot; generated registrations and other source locations are not guessed. [Pinned complete upstream source tree](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property texture_mapping

Texture coordinate mapping settings

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [TexMapping](TexMapping.md)

### property color_mapping

Color mapping settings

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ColorMapping](ColorMapping.md)

### property noise_dimensions

Number of dimensions to output noise for

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"1D"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `1D` | 1D | Use the scalar value W as input | 1 |
| `2D` | 2D | Use the 2D vector (X, Y) as input. The Z component is ignored. | 2 |
| `3D` | 3D | Use the 3D vector (X, Y, Z) as input | 3 |
| `4D` | 4D | Use the 4D vector (X, Y, Z, W) as input | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property noise_type

Type of the Noise texture

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"MULTIFRACTAL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `MULTIFRACTAL` | Multifractal | More uneven result (varies with location), more similar to a real terrain | 0 |
| `RIDGED_MULTIFRACTAL` | Ridged Multifractal | Create sharp peaks | 3 |
| `HYBRID_MULTIFRACTAL` | Hybrid Multifractal | Create peaks and valleys with different roughness values | 2 |
| `FBM` | fBM | The standard fractal Perlin noise | 1 |
| `HETERO_TERRAIN` | Hetero Terrain | Similar to Hybrid Multifractal creates a heterogeneous terrain, but with the likeness of river channels | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property normalize

Normalize outputs to 0.0 to 1.0 range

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


### function input_template

Input socket template

RNA flags: `use_self=false`, `use_self_type=true`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter index

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [NodeInternalSocketTemplate](NodeInternalSocketTemplate.md)

### function output_template

Output socket template

RNA flags: `use_self=false`, `use_self_type=true`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter index

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter result

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [NodeInternalSocketTemplate](NodeInternalSocketTemplate.md)

## Inherited member routes


Inherited properties:

- [Node](Node.md): `bl_description`, `bl_height_default`, `bl_height_max`, `bl_height_min`, `bl_icon`, `bl_idname`, `bl_label`, `bl_static_type`, `bl_width_default`, `bl_width_max`, `bl_width_min`, `color`, `color_tag`, `dimensions`, `height`, `hide`, `inputs`, `internal_links`, `label`, `location`, `location_absolute`, `mute`, `name`, `outputs`, `parent`, `select`, `show_options`, `show_preview`, `show_texture`, `type`, `use_custom_color`, `warning_propagation`, `width`.

Inherited functions:

- [Node](Node.md): `copy`, `debug_zone_body_lazy_function_graph`, `debug_zone_lazy_function_graph`, `draw_buttons`, `draw_buttons_ext`, `draw_label`, `free`, `init`, `insert_link`, `is_registered_node_type`, `poll`, `poll_instance`, `socket_value_update`, `update`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of ShaderNodeTexNoise](../../../Capability%20Library/Blender%20Members/Types/ShaderNodeTexNoise/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
