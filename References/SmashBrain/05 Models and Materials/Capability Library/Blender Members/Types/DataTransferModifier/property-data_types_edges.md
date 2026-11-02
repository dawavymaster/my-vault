---
title: "bpy.types.DataTransferModifier.data_types_edges (property)"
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
symbol_key: "DataTransferModifier:property:data_types_edges"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "5a3833b487a0720247fdfd68d6f44de1c3da941ff7220fb478276657a01965f2"
source_json_path: "types.DataTransferModifier.own_properties[7]"
---

# bpy.types.DataTransferModifier.data\_types\_edges (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/DataTransferModifier.md) · [Subject](../../Subjects/Modifiers.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Which edge data layers to transfer

## Property metadata

- `identifier`: `"data_types_edges"`
- `name`: `"Edge Data Types"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default_flag`: `["SHARP_EDGE"]`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| SHARP\_EDGE | Sharp | Transfer sharp mark | 256 |
| SEAM | UV Seam | Transfer UV seam mark | 512 |
| CREASE | Crease | Transfer subdivision crease values | 1024 |
| BEVEL\_WEIGHT\_EDGE | Bevel Weight | Transfer bevel weights | 2048 |
| FREESTYLE\_EDGE | Freestyle | Transfer Freestyle edge mark | 4096 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `5a3833b487a0720247fdfd68d6f44de1c3da941ff7220fb478276657a01965f2`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_modifier.cc:7236](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_modifier.cc#L7236) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_modifier.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
