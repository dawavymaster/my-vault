---
title: "bpy.types.BlendImportContextItem.import_info (property)"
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
symbol_key: "BlendImportContextItem:property:import_info"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "ffc8fc62292731028cd417eb8b535295576d683419d87e422aba3309f0971ec9"
source_json_path: "types.BlendImportContextItem.own_properties[4]"
---

# bpy.types.BlendImportContextItem.import\_info (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/BlendImportContextItem.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Various status info about an item after it has been imported

## Property metadata

- `identifier`: `"import_info"`
- `name`: `"Import Info"`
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
- `default_flag`: `["INDIRECT_USAGE"]`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| INDIRECT\_USAGE |  | That item was added for an indirectly imported ID, as a dependency of another data-block | 1 |
| LIBOVERRIDE\_DEPENDENCY |  | That item represents an ID also used as liboverride dependency (either directly, as a liboverride reference, or indirectly, as data used by a liboverride reference). It should never be directly made local. Mutually exclusive with \`LIBOVERRIDE\_DEPENDENCY\_ONLY\` | 2 |
| LIBOVERRIDE\_DEPENDENCY\_ONLY |  | That item represents an ID only used as liboverride dependency (either directly or indirectly, see \`LIBOVERRIDE\_DEPENDENCY\` for precisions). It should not be considered during the 'make local' (append) process, and remain purely linked data. Mutually exclusive with \`LIBOVERRIDE\_DEPENDENCY\` | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `ffc8fc62292731028cd417eb8b535295576d683419d87e422aba3309f0971ec9`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_blendfile\_import.cc:279](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_blendfile_import.cc#L279) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_blendfile_import.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
