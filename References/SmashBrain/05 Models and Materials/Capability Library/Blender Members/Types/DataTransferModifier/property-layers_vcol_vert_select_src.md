---
title: "bpy.types.DataTransferModifier.layers_vcol_vert_select_src (property)"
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
symbol_key: "DataTransferModifier:property:layers_vcol_vert_select_src"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "a436e5905317cfe29155f01c7b0e9a02a7f27a40fbda2215f4ba5622c5a892cb"
source_json_path: "types.DataTransferModifier.own_properties[19]"
---

# bpy.types.DataTransferModifier.layers\_vcol\_vert\_select\_src (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/DataTransferModifier.md) · [Subject](../../Subjects/Modifiers.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Which layers to transfer, in case of multi-layers types

## Property metadata

- `identifier`: `"layers_vcol_vert_select_src"`
- `name`: `"Source Layers Selection"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"ALL"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ACTIVE | Active Layer | Only transfer active data layer | -1 |
| ALL | All Layers | Transfer all data layers | -2 |
| BONE\_SELECT | Selected Pose Bones | Transfer all vertex groups used by selected pose bones | -257 |
| BONE\_DEFORM | Deform Pose Bones | Transfer all vertex groups used by deform bones | -258 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `a436e5905317cfe29155f01c7b0e9a02a7f27a40fbda2215f4ba5622c5a892cb`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_modifier.cc:7236](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_modifier.cc#L7236) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_modifier.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
