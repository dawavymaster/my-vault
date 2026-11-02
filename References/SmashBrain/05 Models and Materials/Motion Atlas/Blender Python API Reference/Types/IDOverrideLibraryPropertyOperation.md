---
title: "bpy.types.IDOverrideLibraryPropertyOperation"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.IDOverrideLibraryPropertyOperation.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.IDOverrideLibraryPropertyOperation

[Archive index](../INDEX.md) · [Subject route](../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [IDOverrideLibraryPropertyOperation](https://docs.blender.org/api/4.4/bpy.types.IDOverrideLibraryPropertyOperation.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `IDOverrideLibraryPropertyOperation`
- Python name exposed in `bpy.types`: `IDOverrideLibraryPropertyOperation`
- RNA display name: ID Library Override Property Operation

Description of an override operation over an overridden property

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_ID.cc:1816](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_ID.cc#L1816) · [preserved source](../Sources/source/blender/makesrna/intern/rna_ID.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property operation

What override operation is performed

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"REPLACE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NOOP` | No-Op | Does nothing, prevents adding actual overrides (NOT USED) | 0 |
| `REPLACE` | Replace | Replace value of reference by overriding one | 1 |
| `DIFF_ADD` | Differential | Stores and apply difference between reference and local value (NOT USED) | 101 |
| `DIFF_SUB` | Differential | Stores and apply difference between reference and local value (NOT USED) | 102 |
| `FACT_MULTIPLY` | Factor | Stores and apply multiplication factor between reference and local value (NOT USED) | 103 |
| `INSERT_AFTER` | Insert After | Insert a new item into collection after the one referenced in subitem_reference_name/_id or _index | 201 |
| `INSERT_BEFORE` | Insert Before | Insert a new item into collection before the one referenced in subitem_reference_name/_id or _index (NOT USED) | 202 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property flag

Status flags

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["MANDATORY"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `MANDATORY` | Mandatory | For templates, prevents the user from removing predefined operation (NOT USED) | 1 |
| `LOCKED` | Locked | Prevents the user from modifying that override operation (NOT USED) | 2 |
| `IDPOINTER_MATCH_REFERENCE` | Match Reference | The ID pointer overridden by this operation is expected to match the reference hierarchy | 256 |
| `IDPOINTER_ITEM_USE_ID` | ID Item Use ID Pointer | RNA collections of IDs only, the reference to the item also uses the ID pointer itself, not only its name | 512 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property subitem_reference_name

Used to handle changes into collection

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### property subitem_local_name

Used to handle changes into collection

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### property subitem_reference_id

Collection of IDs only, used to disambiguate between potential IDs with same name from different libraries

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ID](ID.md)

### property subitem_local_id

Collection of IDs only, used to disambiguate between potential IDs with same name from different libraries

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ID](ID.md)

### property subitem_reference_index

Used to handle changes into collection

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
- `hard_min`: `-1`
- `hard_max`: `2147483647`
- `soft_min`: `-1`
- `soft_max`: `2147483647`
- `step`: `1`
- `default`: `-1`
- `default_array`: `[]`

### property subitem_local_index

Used to handle changes into collection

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
- `hard_min`: `-1`
- `hard_max`: `2147483647`
- `soft_min`: `-1`
- `soft_max`: `2147483647`
- `step`: `1`
- `default`: `-1`
- `default_array`: `[]`

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [IDOverrideLibraryProperty](IDOverrideLibraryProperty.md) — property `operations`.
- [IDOverrideLibraryPropertyOperations](IDOverrideLibraryPropertyOperations.md) — function `add`.
- [IDOverrideLibraryPropertyOperations](IDOverrideLibraryPropertyOperations.md) — function `remove`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of IDOverrideLibraryPropertyOperation](../../../Capability%20Library/Blender%20Members/Types/IDOverrideLibraryPropertyOperation/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
