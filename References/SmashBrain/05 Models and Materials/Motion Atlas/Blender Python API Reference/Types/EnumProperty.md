---
title: "bpy.types.EnumProperty"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.EnumProperty.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.EnumProperty

[Archive index](../INDEX.md) · [Subject route](../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [EnumProperty](https://docs.blender.org/api/4.4/bpy.types.EnumProperty.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `EnumProperty`
- Python name exposed in `bpy.types`: `EnumProperty`
- RNA display name: Enum Definition

RNA enumeration property definition, to choose from a number of predefined options

## Structural relationships

RNA base: [Property](Property.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_rna.cc:3724](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_rna.cc#L3724) · [preserved source](../Sources/source/blender/makesrna/intern/rna_rna.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property default

Default value for this enum

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"DUMMY"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `DUMMY` | Dummy |  | 0 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property default_flag

Default value for this enum

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `[]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `DUMMY` | Dummy |  | 0 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property enum_items

Possible values for the property

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [EnumPropertyItem](EnumPropertyItem.md)

### property enum_items_static

Possible values for the property (never calls optional dynamic generation of those)

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [EnumPropertyItem](EnumPropertyItem.md)

### property enum_items_static_ui

Possible values for the property (never calls optional dynamic generation of those). Includes UI elements (separators and section headings).

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [EnumPropertyItem](EnumPropertyItem.md)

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

[Documented own members of EnumProperty](../../../Capability%20Library/Blender%20Members/Types/EnumProperty/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
