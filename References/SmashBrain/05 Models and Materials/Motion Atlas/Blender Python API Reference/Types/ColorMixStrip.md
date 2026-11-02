---
title: "bpy.types.ColorMixStrip"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.ColorMixStrip.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.ColorMixStrip

[Archive index](../INDEX.md) · [Subject route](../Subjects/Materials%20Images%20and%20Textures.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [ColorMixStrip](https://docs.blender.org/api/4.4/bpy.types.ColorMixStrip.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `ColorMixStrip`
- Python name exposed in `bpy.types`: `ColorMixStrip`
- RNA display name: Color Mix Strip

Color Mix Strip

## Structural relationships

RNA base: [EffectStrip](EffectStrip.md).

No exact literal `RNA_def_struct` declaration was located by the source mapper. The type is verified in the installed RNA snapshot; generated registrations and other source locations are not guessed. [Pinned complete upstream source tree](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property input_count

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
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
- `hard_min`: `0`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property input_1

First input for the effect strip

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Strip](Strip.md)

### property input_2

Second input for the effect strip

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Strip](Strip.md)

### property blend_effect

Method for controlling how the strip combines with other strips

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"DARKEN"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `DARKEN` | Darken |  | 46 |
| `MULTIPLY` | Multiply |  | 14 |
| `BURN` | Color Burn |  | 47 |
| `LINEAR_BURN` | Linear Burn |  | 48 |
| `LIGHTEN` | Lighten |  | 44 |
| `SCREEN` | Screen |  | 43 |
| `DODGE` | Color Dodge |  | 45 |
| `ADD` | Add |  | 9 |
| `OVERLAY` | Overlay |  | 49 |
| `SOFT_LIGHT` | Soft Light |  | 51 |
| `HARD_LIGHT` | Hard Light |  | 50 |
| `VIVID_LIGHT` | Vivid Light |  | 54 |
| `LINEAR_LIGHT` | Linear Light |  | 53 |
| `PIN_LIGHT` | Pin Light |  | 52 |
| `DIFFERENCE` | Difference |  | 59 |
| `EXCLUSION` | Exclusion |  | 60 |
| `SUBTRACT` | Subtract |  | 10 |
| `HUE` | Hue |  | 55 |
| `SATURATION` | Saturation |  | 56 |
| `COLOR` | Color |  | 58 |
| `VALUE` | Value |  | 57 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property factor

Percentage of how much the strip's colors affect other strips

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
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [EffectStrip](EffectStrip.md): `alpha_mode`, `color_multiply`, `color_saturation`, `crop`, `multiply_alpha`, `proxy`, `strobe`, `transform`, `use_deinterlace`, `use_flip_x`, `use_flip_y`, `use_float`, `use_proxy`, `use_reverse_frames`.
- [Strip](Strip.md): `blend_alpha`, `blend_type`, `channel`, `color_tag`, `effect_fader`, `frame_duration`, `frame_final_duration`, `frame_final_end`, `frame_final_start`, `frame_offset_end`, `frame_offset_start`, `frame_start`, `lock`, `modifiers`, `mute`, `name`, `override_cache_settings`, `select`, `select_left_handle`, `select_right_handle`, `show_retiming_keys`, `type`, `use_cache_composite`, `use_cache_preprocessed`, `use_cache_raw`, `use_default_fade`, `use_linear_modifiers`.

Inherited functions:

- [Strip](Strip.md): `invalidate_cache`, `move_to_meta`, `parent_meta`, `split`, `strip_elem_from_frame`, `swap`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of ColorMixStrip](../../../Capability%20Library/Blender%20Members/Types/ColorMixStrip/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
