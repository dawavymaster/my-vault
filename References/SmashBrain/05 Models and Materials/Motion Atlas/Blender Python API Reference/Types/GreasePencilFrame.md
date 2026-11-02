---
title: "bpy.types.GreasePencilFrame"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.GreasePencilFrame.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.GreasePencilFrame

[Archive index](../INDEX.md) · [Subject route](../Subjects/Mesh%20and%20Geometry%20Data.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [GreasePencilFrame](https://docs.blender.org/api/4.4/bpy.types.GreasePencilFrame.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `GreasePencilFrame`
- Python name exposed in `bpy.types`: `GreasePencilFrame`
- RNA display name: Grease Pencil Frame

A Grease Pencil keyframe

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_grease_pencil.cc:807](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_grease_pencil.cc#L807) · [preserved source](../Sources/source/blender/makesrna/intern/rna_grease_pencil.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property drawing

A Grease Pencil drawing

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [GreasePencilDrawing](GreasePencilDrawing.md)

### property frame_number

The frame number in the scene

- `type`: `"INT"`
- `subtype`: `"NONE"`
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
- `hard_min`: `-1048574`
- `hard_max`: `1048574`
- `soft_min`: `-1048574`
- `soft_max`: `1048574`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property select

Frame Selection in the Dope Sheet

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

### property keyframe_type

Type of keyframe

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"KEYFRAME"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `KEYFRAME` | Keyframe | Normal keyframe, e.g. for key poses | 0 |
| `BREAKDOWN` | Breakdown | A breakdown pose, e.g. for transitions between key poses | 2 |
| `MOVING_HOLD` | Moving Hold | A keyframe that is part of a moving hold | 4 |
| `EXTREME` | Extreme | An 'extreme' pose, or some other purpose as needed | 1 |
| `JITTER` | Jitter | A filler or baked keyframe for keying on ones, or some other purpose as needed | 3 |
| `GENERATED` | Generated | A key generated automatically by a tool, not manually created | 5 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [GreasePencilFrames](GreasePencilFrames.md) — function `copy`.
- [GreasePencilFrames](GreasePencilFrames.md) — function `move`.
- [GreasePencilFrames](GreasePencilFrames.md) — function `new`.
- [GreasePencilLayer](GreasePencilLayer.md) — function `current_frame`.
- [GreasePencilLayer](GreasePencilLayer.md) — property `frames`.
- [GreasePencilLayer](GreasePencilLayer.md) — function `get_frame_at`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of GreasePencilFrame](../../../Capability%20Library/Blender%20Members/Types/GreasePencilFrame/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
