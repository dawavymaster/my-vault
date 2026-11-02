---
title: "bpy.types.CompositorNodeColorBalance"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.CompositorNodeColorBalance.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.CompositorNodeColorBalance

[Archive index](../INDEX.md) · [Subject route](../Subjects/Compositor%20and%20Texture%20Nodes.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [CompositorNodeColorBalance](https://docs.blender.org/api/4.4/bpy.types.CompositorNodeColorBalance.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `CompositorNodeColorBalance`
- Python name exposed in `bpy.types`: `CompositorNodeColorBalance`
- RNA display name: Color Balance

Adjust color and values

## Structural relationships

RNA base: [CompositorNode](CompositorNode.md).

No exact literal `RNA_def_struct` declaration was located by the source mapper. The type is verified in the installed RNA snapshot; generated registrations and other source locations are not guessed. [Pinned complete upstream source tree](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property correction_method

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
- `default`: `"LIFT_GAMMA_GAIN"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `LIFT_GAMMA_GAIN` | Lift/Gamma/Gain |  | 0 |
| `OFFSET_POWER_SLOPE` | Offset/Power/Slope (ASC-CDL) | ASC-CDL standard color correction | 1 |
| `WHITEPOINT` | White Point | Chromatic adaption from a different white point | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property lift

Correction for shadows

- `type`: `"FLOAT"`
- `subtype`: `"COLOR_GAMMA"`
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
- `soft_max`: `2.0`
- `step`: `0.10000000149011612`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[1.0, 1.0, 1.0]`

### property gamma

Correction for midtones

- `type`: `"FLOAT"`
- `subtype`: `"COLOR_GAMMA"`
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
- `soft_max`: `2.0`
- `step`: `0.10000000149011612`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[1.0, 1.0, 1.0]`

### property gain

Correction for highlights

- `type`: `"FLOAT"`
- `subtype`: `"COLOR_GAMMA"`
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
- `soft_max`: `2.0`
- `step`: `0.10000000149011612`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[1.0, 1.0, 1.0]`

### property offset

Correction for entire tonal range

- `type`: `"FLOAT"`
- `subtype`: `"COLOR_GAMMA"`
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
- `step`: `0.10000000149011612`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0]`

### property power

Correction for midtones

- `type`: `"FLOAT"`
- `subtype`: `"COLOR_GAMMA"`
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
- `soft_max`: `2.0`
- `step`: `0.10000000149011612`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[1.0, 1.0, 1.0]`

### property slope

Correction for highlights

- `type`: `"FLOAT"`
- `subtype`: `"COLOR_GAMMA"`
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
- `soft_max`: `2.0`
- `step`: `0.10000000149011612`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[1.0, 1.0, 1.0]`

### property offset_basis

Support negative color by using this as the RGB basis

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
- `soft_min`: `-1.0`
- `soft_max`: `1.0`
- `step`: `1.0`
- `precision`: `2`
- `default`: `0.0`
- `default_array`: `[]`

### property input_temperature

Color temperature of the input's white point

- `type`: `"FLOAT"`
- `subtype`: `"COLOR_TEMPERATURE"`
- `unit`: `"COLOR_TEMPERATURE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `1800.0`
- `hard_max`: `100000.0`
- `soft_min`: `2000.0`
- `soft_max`: `11000.0`
- `step`: `100.0`
- `precision`: `0`
- `default`: `6500.0`
- `default_array`: `[]`

### property input_tint

Color tint of the input's white point (the default of 10 matches daylight)

- `type`: `"FLOAT"`
- `subtype`: `"FACTOR"`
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
- `hard_min`: `-500.0`
- `hard_max`: `500.0`
- `soft_min`: `-150.0`
- `soft_max`: `150.0`
- `step`: `1.0`
- `precision`: `1`
- `default`: `10.0`
- `default_array`: `[]`

### property input_whitepoint

The color which gets mapped to white (automatically converted to/from temperature and tint)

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

### property output_temperature

Color temperature of the output's white point

- `type`: `"FLOAT"`
- `subtype`: `"COLOR_TEMPERATURE"`
- `unit`: `"COLOR_TEMPERATURE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `1800.0`
- `hard_max`: `100000.0`
- `soft_min`: `2000.0`
- `soft_max`: `11000.0`
- `step`: `100.0`
- `precision`: `0`
- `default`: `6500.0`
- `default_array`: `[]`

### property output_tint

Color tint of the output's white point (the default of 10 matches daylight)

- `type`: `"FLOAT"`
- `subtype`: `"FACTOR"`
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
- `hard_min`: `-500.0`
- `hard_max`: `500.0`
- `soft_min`: `-150.0`
- `soft_max`: `150.0`
- `step`: `1.0`
- `precision`: `1`
- `default`: `10.0`
- `default_array`: `[]`

### property output_whitepoint

The color which gets white gets mapped to (automatically converted to/from temperature and tint)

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
- [CompositorNode](CompositorNode.md): `tag_need_exec`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of CompositorNodeColorBalance](../../../Capability%20Library/Blender%20Members/Types/CompositorNodeColorBalance/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
