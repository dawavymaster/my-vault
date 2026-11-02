---
title: "bpy.types.IDOverrideLibraryPropertyOperations"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.IDOverrideLibraryPropertyOperations.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.IDOverrideLibraryPropertyOperations

[Archive index](../INDEX.md) · [Subject route](../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [IDOverrideLibraryPropertyOperations](https://docs.blender.org/api/4.4/bpy.types.IDOverrideLibraryPropertyOperations.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `IDOverrideLibraryPropertyOperations`
- Python name exposed in `bpy.types`: `IDOverrideLibraryPropertyOperations`
- RNA display name: Override Operations

Collection of override operations

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_ID.cc:1904](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_ID.cc#L1904) · [preserved source](../Sources/source/blender/makesrna/intern/rna_ID.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.
No additional properties are defined at this RNA level. See inherited members below.

## Functions defined at this RNA level


### function add

Add a new operation

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter operation

What override operation is performed

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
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

#### parameter use_id

Whether the found or created liboverride operation should use ID pointers or not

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

#### parameter subitem_reference_name

Used to handle insertions or ID replacements into collection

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

#### parameter subitem_local_name

Used to handle insertions or ID replacements into collection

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

#### parameter subitem_reference_id

Used to handle ID replacements into collection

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

#### parameter subitem_local_id

Used to handle ID replacements into collection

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

#### parameter subitem_reference_index

Used to handle insertions or ID replacements into collection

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
- `hard_min`: `-1`
- `hard_max`: `2147483647`
- `soft_min`: `-1`
- `soft_max`: `2147483647`
- `step`: `1`
- `default`: `-1`
- `default_array`: `[]`

#### parameter subitem_local_index

Used to handle insertions or ID replacements into collection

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
- `hard_min`: `-1`
- `hard_max`: `2147483647`
- `soft_min`: `-1`
- `soft_max`: `2147483647`
- `step`: `1`
- `default`: `-1`
- `default_array`: `[]`

#### parameter property

Created operation

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [IDOverrideLibraryPropertyOperation](IDOverrideLibraryPropertyOperation.md)

### function remove

Remove and delete an operation

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter operation

Override operation to be deleted

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [IDOverrideLibraryPropertyOperation](IDOverrideLibraryPropertyOperation.md)

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [IDOverrideLibraryProperty](IDOverrideLibraryProperty.md) — property container/interface `operations`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of IDOverrideLibraryPropertyOperations](../../../Capability%20Library/Blender%20Members/Types/IDOverrideLibraryPropertyOperations/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
