---
title: "bpy.types.IDOverrideLibraryPropertyOperation.operation (property)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "property"
symbol_key: "IDOverrideLibraryPropertyOperation:property:operation"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "f93d313d937e7d8f1e866d077f4c460a059150931fbedf29cb8d70bc1dbb074c"
source_json_path: "types.IDOverrideLibraryPropertyOperation.own_properties[0]"
---

# bpy.types.IDOverrideLibraryPropertyOperation.operation (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/IDOverrideLibraryPropertyOperation.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> What override operation is performed

## Property metadata

- `identifier`: `"operation"`
- `name`: `"Operation"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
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

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `f93d313d937e7d8f1e866d077f4c460a059150931fbedf29cb8d70bc1dbb074c`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_ID.cc:1816](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_ID.cc#L1816) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_ID.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
