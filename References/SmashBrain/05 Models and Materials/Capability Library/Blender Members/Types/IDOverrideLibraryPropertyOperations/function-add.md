---
title: "bpy.types.IDOverrideLibraryPropertyOperations.add (function)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "function"
symbol_key: "IDOverrideLibraryPropertyOperations:function:add"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "e2995fc8d5d6e53943da2e009f620d985a60bffefc88fa9b1e9a2c476cadb185"
source_json_path: "types.IDOverrideLibraryPropertyOperations.own_functions[0]"
---

# bpy.types.IDOverrideLibraryPropertyOperations.add (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/IDOverrideLibraryPropertyOperations.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a new operation

## Function metadata

- `identifier`: `"add"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. operation — input

> What override operation is performed

- `identifier`: `"operation"`
- `name`: `"Operation"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"REPLACE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NOOP | No-Op | Does nothing, prevents adding actual overrides (NOT USED) | 0 |
| REPLACE | Replace | Replace value of reference by overriding one | 1 |
| DIFF\_ADD | Differential | Stores and apply difference between reference and local value (NOT USED) | 101 |
| DIFF\_SUB | Differential | Stores and apply difference between reference and local value (NOT USED) | 102 |
| FACT\_MULTIPLY | Factor | Stores and apply multiplication factor between reference and local value (NOT USED) | 103 |
| INSERT\_AFTER | Insert After | Insert a new item into collection after the one referenced in subitem\_reference\_name/\_id or \_index | 201 |
| INSERT\_BEFORE | Insert Before | Insert a new item into collection before the one referenced in subitem\_reference\_name/\_id or \_index (NOT USED) | 202 |

### 2. use\_id — input

> Whether the found or created liboverride operation should use ID pointers or not

- `identifier`: `"use_id"`
- `name`: `"Use ID Pointer Subitem"`
- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `false`

### 3. subitem\_reference\_name — input

> Used to handle insertions or ID replacements into collection

- `identifier`: `"subitem_reference_name"`
- `name`: `"Subitem Reference Name"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `""`

### 4. subitem\_local\_name — input

> Used to handle insertions or ID replacements into collection

- `identifier`: `"subitem_local_name"`
- `name`: `"Subitem Local Name"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `""`

### 5. subitem\_reference\_id — input

> Used to handle ID replacements into collection

- `identifier`: `"subitem_reference_id"`
- `name`: `"Subitem Reference ID"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"ID"`
- `srna`: `null`

### 6. subitem\_local\_id — input

> Used to handle ID replacements into collection

- `identifier`: `"subitem_local_id"`
- `name`: `"Subitem Local ID"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"ID"`
- `srna`: `null`

### 7. subitem\_reference\_index — input

> Used to handle insertions or ID replacements into collection

- `identifier`: `"subitem_reference_index"`
- `name`: `"Subitem Reference Index"`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `-1`
- `hard_max`: `2147483647`
- `soft_min`: `-1`
- `soft_max`: `2147483647`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `-1`

### 8. subitem\_local\_index — input

> Used to handle insertions or ID replacements into collection

- `identifier`: `"subitem_local_index"`
- `name`: `"Subitem Local Index"`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `-1`
- `hard_max`: `2147483647`
- `soft_min`: `-1`
- `soft_max`: `2147483647`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `-1`

### 9. property — output

> Created operation

- `identifier`: `"property"`
- `name`: `"New Operation"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"IDOverrideLibraryPropertyOperation"`
- `srna`: `null`

## Recorded type relationships

- [subitem\_reference\_id.fixed\_type → ID](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ID.md) · [documented own members](../ID/INDEX.md)
- [subitem\_local\_id.fixed\_type → ID](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ID.md) · [documented own members](../ID/INDEX.md)
- [property.fixed\_type → IDOverrideLibraryPropertyOperation](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/IDOverrideLibraryPropertyOperation.md) · [documented own members](../IDOverrideLibraryPropertyOperation/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `e2995fc8d5d6e53943da2e009f620d985a60bffefc88fa9b1e9a2c476cadb185`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_ID.cc:1904](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_ID.cc#L1904) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_ID.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
