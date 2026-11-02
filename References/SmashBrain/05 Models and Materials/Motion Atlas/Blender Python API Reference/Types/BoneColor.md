---
title: "bpy.types.BoneColor"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.BoneColor.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.BoneColor

[Archive index](../INDEX.md) · [Subject route](../Subjects/Animation%20and%20Rigging.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [BoneColor](https://docs.blender.org/api/4.4/bpy.types.BoneColor.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `BoneColor`
- Python name exposed in `bpy.types`: `BoneColor`
- RNA display name: BoneColor

Theme color or custom color of a bone

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_armature.cc:1133](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_armature.cc#L1133) · [preserved source](../Sources/source/blender/makesrna/intern/rna_armature.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property palette

Color palette to use

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"DEFAULT"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `DEFAULT` | Default Colors |  | 0 |
| `THEME01` | 01 - Theme Color Set |  | 1 |
| `THEME02` | 02 - Theme Color Set |  | 2 |
| `THEME03` | 03 - Theme Color Set |  | 3 |
| `THEME04` | 04 - Theme Color Set |  | 4 |
| `THEME05` | 05 - Theme Color Set |  | 5 |
| `THEME06` | 06 - Theme Color Set |  | 6 |
| `THEME07` | 07 - Theme Color Set |  | 7 |
| `THEME08` | 08 - Theme Color Set |  | 8 |
| `THEME09` | 09 - Theme Color Set |  | 9 |
| `THEME10` | 10 - Theme Color Set |  | 10 |
| `THEME11` | 11 - Theme Color Set |  | 11 |
| `THEME12` | 12 - Theme Color Set |  | 12 |
| `THEME13` | 13 - Theme Color Set |  | 13 |
| `THEME14` | 14 - Theme Color Set |  | 14 |
| `THEME15` | 15 - Theme Color Set |  | 15 |
| `THEME16` | 16 - Theme Color Set |  | 16 |
| `THEME17` | 17 - Theme Color Set |  | 17 |
| `THEME18` | 18 - Theme Color Set |  | 18 |
| `THEME19` | 19 - Theme Color Set |  | 19 |
| `THEME20` | 20 - Theme Color Set |  | 20 |
| `CUSTOM` | Custom Color Set |  | -1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property is_custom

A color palette is user-defined, instead of using a theme-defined one

- `type`: `"BOOLEAN"`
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
- `default`: `false`
- `default_array`: `[]`

### property custom

The custom bone colors, used when palette is 'CUSTOM'

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ThemeBoneColorSet](ThemeBoneColorSet.md)

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [Bone](Bone.md) — property `color`.
- [EditBone](EditBone.md) — property `color`.
- [PoseBone](PoseBone.md) — property `color`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of BoneColor](../../../Capability%20Library/Blender%20Members/Types/BoneColor/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
