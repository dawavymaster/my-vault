---
title: "bpy.types.CollectionProperty"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.CollectionProperty.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.CollectionProperty

[Archive index](../INDEX.md) · [Subject route](../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [CollectionProperty](https://docs.blender.org/api/4.4/bpy.types.CollectionProperty.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `CollectionProperty`
- Python name exposed in `bpy.types`: `CollectionProperty`
- RNA display name: Collection Definition

RNA collection property to define lists, arrays and mappings

## Structural relationships

RNA base: [Property](Property.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_rna.cc:3738](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_rna.cc#L3738) · [preserved source](../Sources/source/blender/makesrna/intern/rna_rna.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property fixed_type

Fixed pointer type, empty if variable type

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Struct](Struct.md)

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [Property](Property.md): `description`, `icon`, `identifier`, `is_animatable`, `is_argument_optional`, `is_enum_flag`, `is_hidden`, `is_library_editable`, `is_never_none`, `is_output`, `is_overridable`, `is_path_output`, `is_readonly`, `is_registered`, `is_registered_optional`, `is_required`, `is_runtime`, `is_skip_preset`, `is_skip_save`, `name`, `srna`, `subtype`, `tags`, `translation_context`, `type`, `unit`.
No inherited functions are exposed in this snapshot.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of CollectionProperty](../../../Capability%20Library/Blender%20Members/Types/CollectionProperty/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
