---
title: "bpy.types.Stereo3dFormat"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.Stereo3dFormat.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.Stereo3dFormat

[Archive index](../INDEX.md) · [Subject route](../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [Stereo3dFormat](https://docs.blender.org/api/4.4/bpy.types.Stereo3dFormat.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `Stereo3dFormat`
- Python name exposed in `bpy.types`: `Stereo3dFormat`
- RNA display name: Stereo Output

Settings for stereo output

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_scene.cc:6165](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L6165) · [preserved source](../Sources/source/blender/makesrna/intern/rna_scene.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property display_mode

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"ANAGLYPH"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ANAGLYPH` | Anaglyph | Render views for left and right eyes as two differently filtered colors in a single image (anaglyph glasses are required) | 0 |
| `INTERLACE` | Interlace | Render views for left and right eyes interlaced in a single image (3D-ready monitor is required) | 1 |
| `SIDEBYSIDE` | Side-by-Side | Render views for left and right eyes side-by-side | 3 |
| `TOPBOTTOM` | Top-Bottom | Render views for left and right eyes one above another | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property anaglyph_type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"RED_CYAN"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `RED_CYAN` | Red-Cyan |  | 0 |
| `GREEN_MAGENTA` | Green-Magenta |  | 1 |
| `YELLOW_BLUE` | Yellow-Blue |  | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property interlace_type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"ROW_INTERLEAVED"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ROW_INTERLEAVED` | Row Interleaved |  | 0 |
| `COLUMN_INTERLEAVED` | Column Interleaved |  | 1 |
| `CHECKERBOARD_INTERLEAVED` | Checkerboard Interleaved |  | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_interlace_swap

Swap left and right stereo channels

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

### property use_sidebyside_crosseyed

Right eye should see left image and vice versa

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

### property use_squeezed_frame

Combine both views in a squeezed image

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

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [Image](Image.md) — property `stereo_3d_format`.
- [ImageFormatSettings](ImageFormatSettings.md) — property `stereo_3d_format`.
- [ImageStrip](ImageStrip.md) — property `stereo_3d_format`.
- [MovieStrip](MovieStrip.md) — property `stereo_3d_format`.
- [UILayout](UILayout.md) — function `template_image_stereo_3d`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of Stereo3dFormat](../../../Capability%20Library/Blender%20Members/Types/Stereo3dFormat/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
