---
title: "bpy.types.StripTransform"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.StripTransform.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.StripTransform

[Archive index](../INDEX.md) · [Subject route](../Subjects/Video%20Audio%20and%20Tracking.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [StripTransform](https://docs.blender.org/api/4.4/bpy.types.StripTransform.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `StripTransform`
- Python name exposed in `bpy.types`: `StripTransform`
- RNA display name: Strip Transform

Transform parameters for a sequence strip

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_sequencer.cc:1722](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_sequencer.cc#L1722) · [preserved source](../Sources/source/blender/makesrna/intern/rna_sequencer.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property scale_x

Scale along X axis

- `type`: `"FLOAT"`
- `subtype`: `"UNSIGNED"`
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
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `3.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[]`

### property scale_y

Scale along Y axis

- `type`: `"FLOAT"`
- `subtype`: `"UNSIGNED"`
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
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `3.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[]`

### property offset_x

Move along X axis

- `type`: `"FLOAT"`
- `subtype`: `"PIXEL"`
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
- `soft_min`: `-3.4028234663852886e+38`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `100.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property offset_y

Move along Y axis

- `type`: `"FLOAT"`
- `subtype`: `"PIXEL"`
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
- `soft_min`: `-3.4028234663852886e+38`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `100.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property rotation

Rotate around image center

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
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property origin

Origin of image for transformation

- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `2`
- `array_dimensions`: `[2, 0, 0]`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0]`

### property filter

Type of filter to use for image transformation

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"AUTO"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `AUTO` | Auto | Automatically choose filter based on scaling factor | -1 |
| `NEAREST` | Nearest | Use nearest sample | 0 |
| `BILINEAR` | Bilinear | Interpolate between 2×2 samples | 1 |
| `CUBIC_MITCHELL` | Cubic Mitchell | Cubic Mitchell filter on 4×4 samples | 4 |
| `CUBIC_BSPLINE` | Cubic B-Spline | Cubic B-Spline filter (blurry but no ringing) on 4×4 samples | 3 |
| `BOX` | Box | Averages source image samples that fall under destination pixel | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [EffectStrip](EffectStrip.md) — property `transform`.
- [ImageStrip](ImageStrip.md) — property `transform`.
- [MaskStrip](MaskStrip.md) — property `transform`.
- [MetaStrip](MetaStrip.md) — property `transform`.
- [MovieClipStrip](MovieClipStrip.md) — property `transform`.
- [MovieStrip](MovieStrip.md) — property `transform`.
- [SceneStrip](SceneStrip.md) — property `transform`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of StripTransform](../../../Capability%20Library/Blender%20Members/Types/StripTransform/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
