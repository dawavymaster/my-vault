---
title: "bpy.types.SpaceProperties"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.SpaceProperties.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.SpaceProperties

[Archive index](../INDEX.md) · [Subject route](../Subjects/Interface%20Editors%20and%20Input.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [SpaceProperties](https://docs.blender.org/api/4.4/bpy.types.SpaceProperties.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `SpaceProperties`
- Python name exposed in `bpy.types`: `SpaceProperties`
- RNA display name: Properties Space

Properties space data

## Structural relationships

RNA base: [Space](Space.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_space.cc:5644](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_space.cc#L5644) · [preserved source](../Sources/source/blender/makesrna/intern/rna_space.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property context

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
- `default`: `"RENDER"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `TOOL` | Tool | Active Tool and Workspace settings | 14 |
| `SCENE` | Scene | Scene Properties | 1 |
| `RENDER` | Render | Render Properties | 0 |
| `OUTPUT` | Output | Output Properties | 16 |
| `VIEW_LAYER` | View Layer | View Layer Properties | 13 |
| `WORLD` | World | World Properties | 2 |
| `COLLECTION` | Collection | Collection Properties | 17 |
| `OBJECT` | Object | Object Properties | 3 |
| `CONSTRAINT` | Constraints | Object Constraint Properties | 11 |
| `MODIFIER` | Modifiers | Modifier Properties | 10 |
| `DATA` | Data | Object Data Properties | 4 |
| `BONE` | Bone | Bone Properties | 9 |
| `BONE_CONSTRAINT` | Bone Constraints | Bone Constraint Properties | 12 |
| `MATERIAL` | Material | Material Properties | 5 |
| `TEXTURE` | Texture | Texture Properties | 6 |
| `PARTICLES` | Particles | Particle Properties | 7 |
| `PHYSICS` | Physics | Physics Properties | 8 |
| `SHADERFX` | Effects | Visual Effects Properties | 15 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property pin_id

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ID](ID.md)

### property use_pin_id

Use the pinned context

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

### property tab_search_results

Whether or not each visible tab has a search result

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property search_filter

Live search filtering string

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

### property outliner_sync

Change to the corresponding tab when outliner data icons are clicked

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
| `ALWAYS` | Always | Always change tabs when clicking an icon in an outliner | 2 |
| `NEVER` | Never | Never change tabs when clicking an icon in an outliner | 1 |
| `AUTO` | Auto | Change tabs only when this editor shares a border with an outliner | 0 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [Space](Space.md): `show_locked_time`, `show_region_header`, `type`.
No inherited functions are exposed in this snapshot.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of SpaceProperties](../../../Capability%20Library/Blender%20Members/Types/SpaceProperties/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
