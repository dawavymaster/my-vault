---
title: "bpy.types.FModifierCycles"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.FModifierCycles.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.FModifierCycles

[Archive index](../INDEX.md) · [Subject route](../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [FModifierCycles](https://docs.blender.org/api/4.4/bpy.types.FModifierCycles.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `FModifierCycles`
- Python name exposed in `bpy.types`: `FModifierCycles`
- RNA display name: Cycles F-Modifier

Repeat the values of the modified F-Curve

## Structural relationships

RNA base: [FModifier](FModifier.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_fcurve.cc:1503](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_fcurve.cc#L1503) · [preserved source](../Sources/source/blender/makesrna/intern/rna_fcurve.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property mode_before

Cycling mode to use before first keyframe

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | No Cycles | Don't do anything | 0 |
| `REPEAT` | Repeat Motion | Repeat keyframe range as-is | 1 |
| `REPEAT_OFFSET` | Repeat with Offset | Repeat keyframe range, but with offset based on gradient between start and end values | 2 |
| `MIRROR` | Repeat Mirrored | Alternate between forward and reverse playback of keyframe range | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property cycles_before

Maximum number of cycles to allow before first keyframe (0 = infinite)

- `type`: `"INT"`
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
- `hard_min`: `-32768`
- `hard_max`: `32767`
- `soft_min`: `-32768`
- `soft_max`: `32767`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property mode_after

Cycling mode to use after last keyframe

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | No Cycles | Don't do anything | 0 |
| `REPEAT` | Repeat Motion | Repeat keyframe range as-is | 1 |
| `REPEAT_OFFSET` | Repeat with Offset | Repeat keyframe range, but with offset based on gradient between start and end values | 2 |
| `MIRROR` | Repeat Mirrored | Alternate between forward and reverse playback of keyframe range | 3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property cycles_after

Maximum number of cycles to allow after last keyframe (0 = infinite)

- `type`: `"INT"`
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
- `hard_min`: `-32768`
- `hard_max`: `32767`
- `soft_min`: `-32768`
- `soft_max`: `32767`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [FModifier](FModifier.md): `active`, `blend_in`, `blend_out`, `frame_end`, `frame_start`, `influence`, `is_valid`, `mute`, `name`, `show_expanded`, `type`, `use_influence`, `use_restricted_range`.
No inherited functions are exposed in this snapshot.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of FModifierCycles](../../../Capability%20Library/Blender%20Members/Types/FModifierCycles/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
