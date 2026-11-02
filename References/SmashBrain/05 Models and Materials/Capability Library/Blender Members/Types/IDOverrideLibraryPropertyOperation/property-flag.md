---
title: "bpy.types.IDOverrideLibraryPropertyOperation.flag (property)"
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
symbol_key: "IDOverrideLibraryPropertyOperation:property:flag"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "778715000880a26ea730ed5d2c5f16c34100f6afb75a6fabed15d113b9a7697d"
source_json_path: "types.IDOverrideLibraryPropertyOperation.own_properties[1]"
---

# bpy.types.IDOverrideLibraryPropertyOperation.flag (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/IDOverrideLibraryPropertyOperation.md) · [Subject](../../Subjects/Scene%20Objects%20and%20Data%20Management.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Status flags

## Property metadata

- `identifier`: `"flag"`
- `name`: `"Flags"`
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
- `default_flag`: `["MANDATORY"]`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| MANDATORY | Mandatory | For templates, prevents the user from removing predefined operation (NOT USED) | 1 |
| LOCKED | Locked | Prevents the user from modifying that override operation (NOT USED) | 2 |
| IDPOINTER\_MATCH\_REFERENCE | Match Reference | The ID pointer overridden by this operation is expected to match the reference hierarchy | 256 |
| IDPOINTER\_ITEM\_USE\_ID | ID Item Use ID Pointer | RNA collections of IDs only, the reference to the item also uses the ID pointer itself, not only its name | 512 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `778715000880a26ea730ed5d2c5f16c34100f6afb75a6fabed15d113b9a7697d`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_ID.cc:1816](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_ID.cc#L1816) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_ID.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
