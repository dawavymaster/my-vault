---
title: "bpy.types.Strip"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.Strip.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.Strip

[Archive index](../INDEX.md) · [Subject route](../Subjects/Video%20Audio%20and%20Tracking.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [Strip](https://docs.blender.org/api/4.4/bpy.types.Strip.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `Strip`
- Python name exposed in `bpy.types`: `Strip`
- RNA display name: Strip

Sequence strip in the sequence editor

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Archived immediate RNA subclasses: [EffectStrip](EffectStrip.md), [ImageStrip](ImageStrip.md), [MaskStrip](MaskStrip.md), [MetaStrip](MetaStrip.md), [MovieClipStrip](MovieClipStrip.md), [MovieStrip](MovieStrip.md), [SceneStrip](SceneStrip.md), [SoundStrip](SoundStrip.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_sequencer.cc:2102](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_sequencer.cc#L2102) · [preserved source](../Sources/source/blender/makesrna/intern/rna_sequencer.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property name

_No description is exposed for this field in this RNA snapshot._

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### property type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"IMAGE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `IMAGE` | Image |  | 0 |
| `META` | Meta |  | 1 |
| `SCENE` | Scene |  | 2 |
| `MOVIE` | Movie |  | 3 |
| `MOVIECLIP` | Clip |  | 6 |
| `MASK` | Mask |  | 7 |
| `SOUND` | Sound |  | 4 |
| `CROSS` | Cross |  | 8 |
| `ADD` | Add |  | 9 |
| `SUBTRACT` | Subtract |  | 10 |
| `ALPHA_OVER` | Alpha Over |  | 11 |
| `ALPHA_UNDER` | Alpha Under |  | 12 |
| `GAMMA_CROSS` | Gamma Cross |  | 13 |
| `MULTIPLY` | Multiply |  | 14 |
| `OVER_DROP` | Over Drop |  | 15 |
| `WIPE` | Wipe |  | 25 |
| `GLOW` | Glow |  | 26 |
| `TRANSFORM` | Transform |  | 27 |
| `COLOR` | Color |  | 28 |
| `SPEED` | Speed |  | 29 |
| `MULTICAM` | Multicam Selector |  | 30 |
| `ADJUSTMENT` | Adjustment Layer |  | 31 |
| `GAUSSIAN_BLUR` | Gaussian Blur |  | 40 |
| `TEXT` | Text |  | 41 |
| `COLORMIX` | Color Mix |  | 42 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property select

_No description is exposed for this field in this RNA snapshot._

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

### property select_left_handle

_No description is exposed for this field in this RNA snapshot._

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

### property select_right_handle

_No description is exposed for this field in this RNA snapshot._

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

### property mute

Disable strip so that it cannot be viewed in the output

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

### property lock

Lock strip so that it cannot be transformed

- `type`: `"BOOLEAN"`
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
- `default`: `false`
- `default_array`: `[]`

### property frame_final_duration

The length of the contents of this strip after the handles are applied

- `type`: `"INT"`
- `subtype`: `"TIME"`
- `unit`: `"TIME"`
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
- `hard_max`: `1048574`
- `soft_min`: `1`
- `soft_max`: `1048574`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property frame_duration

The length of the contents of this strip before the handles are applied

- `type`: `"INT"`
- `subtype`: `"TIME"`
- `unit`: `"TIME"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `1`
- `hard_max`: `1048574`
- `soft_min`: `1`
- `soft_max`: `1048574`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property frame_start

X position where the strip begins

- `type`: `"FLOAT"`
- `subtype`: `"TIME"`
- `unit`: `"TIME"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `1048574.0`
- `step`: `100.0`
- `precision`: `0`
- `default`: `0.0`
- `default_array`: `[]`

### property frame_final_start

Start frame displayed in the sequence editor after offsets are applied, setting this is equivalent to moving the handle, not the actual start frame

- `type`: `"INT"`
- `subtype`: `"TIME"`
- `unit`: `"TIME"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `-10000`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property frame_final_end

End frame displayed in the sequence editor after offsets are applied

- `type`: `"INT"`
- `subtype`: `"TIME"`
- `unit`: `"TIME"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `-10000`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property frame_offset_start

_No description is exposed for this field in this RNA snapshot._

- `type`: `"FLOAT"`
- `subtype`: `"TIME"`
- `unit`: `"TIME"`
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
- `soft_min`: `0.0`
- `soft_max`: `1048574.0`
- `step`: `100.0`
- `precision`: `0`
- `default`: `0.0`
- `default_array`: `[]`

### property frame_offset_end

_No description is exposed for this field in this RNA snapshot._

- `type`: `"FLOAT"`
- `subtype`: `"TIME"`
- `unit`: `"TIME"`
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
- `soft_min`: `0.0`
- `soft_max`: `1048574.0`
- `step`: `100.0`
- `precision`: `0`
- `default`: `0.0`
- `default_array`: `[]`

### property channel

Y position of the sequence strip

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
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
- `hard_max`: `128`
- `soft_min`: `1`
- `soft_max`: `128`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property use_linear_modifiers

Calculate modifiers in linear space instead of sequencer's space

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

### property blend_type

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
- `default`: `"ALPHA_OVER"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `REPLACE` | Replace |  | 0 |
| `CROSS` | Cross |  | 8 |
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
| `ALPHA_OVER` | Alpha Over |  | 11 |
| `ALPHA_UNDER` | Alpha Under |  | 12 |
| `GAMMA_CROSS` | Gamma Cross |  | 13 |
| `OVER_DROP` | Over Drop |  | 15 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property blend_alpha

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
- `default`: `1.0`
- `default_array`: `[]`

### property effect_fader

Custom fade value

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
- `step`: `0.10000000149011612`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property use_default_fade

Fade effect using the built-in default (usually makes the transition as long as the effect strip)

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

### property color_tag

Color tag for a strip

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"COLOR_01"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | None | Assign no color tag to the collection | -1 |
| `COLOR_01` | Color 01 |  | 0 |
| `COLOR_02` | Color 02 |  | 1 |
| `COLOR_03` | Color 03 |  | 2 |
| `COLOR_04` | Color 04 |  | 3 |
| `COLOR_05` | Color 05 |  | 4 |
| `COLOR_06` | Color 06 |  | 5 |
| `COLOR_07` | Color 07 |  | 6 |
| `COLOR_08` | Color 08 |  | 7 |
| `COLOR_09` | Color 09 |  | 8 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property modifiers

Modifiers affecting this strip

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [StripModifier](StripModifier.md)
- Property collection/interface RNA (`srna`): [StripModifiers](StripModifiers.md)

### property use_cache_raw

Cache raw images read from disk, for faster tweaking of strip parameters at the cost of memory usage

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

### property use_cache_preprocessed

Cache preprocessed images, for faster tweaking of effects at the cost of memory usage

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

### property use_cache_composite

Cache intermediate composited images, for faster tweaking of stacked strips at the cost of memory usage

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

### property override_cache_settings

Override global cache settings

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

### property show_retiming_keys

Show retiming keys, so they can be moved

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


### function strip_elem_from_frame

Return the strip element from a given frame or None

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter frame

The frame to get the strip element from

- `type`: `"INT"`
- `subtype`: `"NONE"`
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
- `hard_min`: `-1048574`
- `hard_max`: `1048574`
- `soft_min`: `-1048574`
- `soft_max`: `1048574`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter elem

strip element of the current frame

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [StripElement](StripElement.md)

### function swap

swap

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter other

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Strip](Strip.md)

### function move_to_meta

move_to_meta

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter meta_sequence

Meta to move the strip into

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Strip](Strip.md)

### function parent_meta

Parent meta

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter sequence

Parent Meta

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Strip](Strip.md)

### function invalidate_cache

Invalidate cached images for strip and all dependent strips

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter type

Cache Type

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"RAW"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `RAW` | Raw |  | 1 |
| `PREPROCESSED` | Preprocessed |  | 2 |
| `COMPOSITE` | Composite |  | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### function split

Split Strip

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter frame

Frame where to split the strip

- `type`: `"INT"`
- `subtype`: `"NONE"`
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
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `-2147483648`
- `soft_max`: `2147483647`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter split_method

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"SOFT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `SOFT` | Soft |  | 0 |
| `HARD` | Hard |  | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter sequence

Right side Strip

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Strip](Strip.md)

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [AddStrip](AddStrip.md) — property `input_1`.
- [AddStrip](AddStrip.md) — property `input_2`.
- [AlphaOverStrip](AlphaOverStrip.md) — property `input_1`.
- [AlphaOverStrip](AlphaOverStrip.md) — property `input_2`.
- [AlphaUnderStrip](AlphaUnderStrip.md) — property `input_1`.
- [AlphaUnderStrip](AlphaUnderStrip.md) — property `input_2`.
- [ColorMixStrip](ColorMixStrip.md) — property `input_1`.
- [ColorMixStrip](ColorMixStrip.md) — property `input_2`.
- [CrossStrip](CrossStrip.md) — property `input_1`.
- [CrossStrip](CrossStrip.md) — property `input_2`.
- [GammaCrossStrip](GammaCrossStrip.md) — property `input_1`.
- [GammaCrossStrip](GammaCrossStrip.md) — property `input_2`.
- [GaussianBlurStrip](GaussianBlurStrip.md) — property `input_1`.
- [GlowStrip](GlowStrip.md) — property `input_1`.
- [MetaStrip](MetaStrip.md) — property `sequences`.
- [MetaStrip](MetaStrip.md) — property `strips`.
- [MultiplyStrip](MultiplyStrip.md) — property `input_1`.
- [MultiplyStrip](MultiplyStrip.md) — property `input_2`.
- [OverDropStrip](OverDropStrip.md) — property `input_1`.
- [OverDropStrip](OverDropStrip.md) — property `input_2`.
- [SequenceEditor](SequenceEditor.md) — property `active_strip`.
- [SequenceEditor](SequenceEditor.md) — function `display_stack`.
- [SequenceEditor](SequenceEditor.md) — property `meta_stack`.
- [SequenceEditor](SequenceEditor.md) — property `sequences`.
- [SequenceEditor](SequenceEditor.md) — property `sequences_all`.
- [SequenceEditor](SequenceEditor.md) — property `strips`.
- [SequenceEditor](SequenceEditor.md) — property `strips_all`.
- [SpeedControlStrip](SpeedControlStrip.md) — property `input_1`.
- [Strip](Strip.md) — function `move_to_meta`.
- [Strip](Strip.md) — function `parent_meta`.
- [Strip](Strip.md) — function `split`.
- [Strip](Strip.md) — function `swap`.
- [StripModifier](StripModifier.md) — property `input_mask_strip`.
- [StripsMeta](StripsMeta.md) — function `new_clip`.
- [StripsMeta](StripsMeta.md) — function `new_effect`.
- [StripsMeta](StripsMeta.md) — function `new_image`.
- [StripsMeta](StripsMeta.md) — function `new_mask`.
- [StripsMeta](StripsMeta.md) — function `new_meta`.
- [StripsMeta](StripsMeta.md) — function `new_movie`.
- [StripsMeta](StripsMeta.md) — function `new_scene`.
- [StripsMeta](StripsMeta.md) — function `new_sound`.
- [StripsMeta](StripsMeta.md) — function `remove`.
- [StripsTopLevel](StripsTopLevel.md) — function `new_clip`.
- [StripsTopLevel](StripsTopLevel.md) — function `new_effect`.
- [StripsTopLevel](StripsTopLevel.md) — function `new_image`.
- [StripsTopLevel](StripsTopLevel.md) — function `new_mask`.
- [StripsTopLevel](StripsTopLevel.md) — function `new_meta`.
- [StripsTopLevel](StripsTopLevel.md) — function `new_movie`.
- [StripsTopLevel](StripsTopLevel.md) — function `new_scene`.
- [StripsTopLevel](StripsTopLevel.md) — function `new_sound`.
- [StripsTopLevel](StripsTopLevel.md) — function `remove`.
- [SubtractStrip](SubtractStrip.md) — property `input_1`.
- [SubtractStrip](SubtractStrip.md) — property `input_2`.
- [TransformStrip](TransformStrip.md) — property `input_1`.
- [WipeStrip](WipeStrip.md) — property `input_1`.
- [WipeStrip](WipeStrip.md) — property `input_2`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of Strip](../../../Capability%20Library/Blender%20Members/Types/Strip/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
