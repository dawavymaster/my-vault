---
title: "bpy.types.WipeStrip"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.WipeStrip.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.WipeStrip

[Archive index](../INDEX.md) · [Subject route](../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [WipeStrip](https://docs.blender.org/api/4.4/bpy.types.WipeStrip.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `WipeStrip`
- Python name exposed in `bpy.types`: `WipeStrip`
- RNA display name: Wipe Strip

Sequence strip creating a wipe transition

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

### property blur_width

Width of the blur for the transition, in percentage relative to the image size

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

### property angle

Angle of the transition

- `type`: `"FLOAT"`
- `subtype`: `"ANGLE"`
- `unit`: `"ROTATION"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1.5707963705062866`
- `hard_max`: `1.5707963705062866`
- `soft_min`: `-1.5707963705062866`
- `soft_max`: `1.5707963705062866`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property direction

Whether to fade in or out

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"OUT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `OUT` | Out |  | 0 |
| `IN` | In |  | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property transition_type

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
- `default`: `"SINGLE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `SINGLE` | Single |  | 0 |
| `DOUBLE` | Double |  | 1 |
| `IRIS` | Iris |  | 2 |
| `CLOCK` | Clock |  | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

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

[Documented own members of WipeStrip](../../../Capability%20Library/Blender%20Members/Types/WipeStrip/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
