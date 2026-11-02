---
title: "bpy.types.BlendImportContext.options (property)"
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
symbol_key: "BlendImportContext:property:options"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "69f9094eced3463a39eae75744ddaaaaa74837773876484e0484ebd68eb37d38"
source_json_path: "types.BlendImportContext.own_properties[1]"
---

# bpy.types.BlendImportContext.options (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/BlendImportContext.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Options for this blendfile import operation

## Property metadata

- `identifier`: `"options"`
- `name`: `""`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default_flag`: `["LINK"]`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| LINK |  | Only link data, instead of appending it | 4 |
| MAKE\_PATHS\_RELATIVE |  | Make paths of used library blendfiles relative to current blendfile | 2 |
| USE\_PLACEHOLDERS |  | Generate a placeholder (empty ID) if not found in any library files | 65536 |
| FORCE\_INDIRECT |  | Force loaded ID to be tagged as indirectly linked (used in reload context only) | 131072 |
| APPEND\_SET\_FAKEUSER |  | Set fake user on appended IDs | 524288 |
| APPEND\_RECURSIVE |  | Append (make local) also indirect dependencies of appended IDs coming from other libraries. NOTE: All IDs (including indirectly linked ones) coming from the same initial library are always made local | 1048576 |
| APPEND\_LOCAL\_ID\_REUSE |  | Try to re-use previously appended matching IDs when appending them again, instead of creating local duplicates | 2097152 |
| APPEND\_ASSET\_DATA\_CLEAR |  | Clear the asset data on append (it is always kept for linked data) | 4194304 |
| SELECT\_OBJECTS |  | Automatically select imported objects | 16 |
| USE\_ACTIVE\_COLLECTION |  | Use the active Collection of the current View Layer to instantiate imported collections and objects | 32 |
| OBDATA\_INSTANCE |  | Instantiate object data IDs (i.e. create objects for them if needed) | 16777216 |
| COLLECTION\_INSTANCE |  | Instantiate collections as empties, instead of linking them into the current view layer | 33554432 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `69f9094eced3463a39eae75744ddaaaaa74837773876484e0484ebd68eb37d38`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_blendfile\_import.cc:437](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_blendfile_import.cc#L437) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_blendfile_import.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
