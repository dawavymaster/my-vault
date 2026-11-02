---
title: "bpy.types.NodeInternalSocketTemplate.type (property)"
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
symbol_key: "NodeInternalSocketTemplate:property:type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "475c5c2ebf9c89accd8ef2ac758327d8a1b92580840621a516ae3ba1e479a474"
source_json_path: "types.NodeInternalSocketTemplate.own_properties[2]"
---

# bpy.types.NodeInternalSocketTemplate.type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeInternalSocketTemplate.md) · [Subject](../../Subjects/Node%20Infrastructure.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Data type of the socket

## Property metadata

- `identifier`: `"type"`
- `name`: `"Type"`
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
- `default`: `"VALUE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| CUSTOM | Custom |  | -1 |
| VALUE | Value |  | 0 |
| INT | Integer |  | 6 |
| BOOLEAN | Boolean |  | 4 |
| VECTOR | Vector |  | 1 |
| ROTATION | Rotation |  | 14 |
| MATRIX | Matrix |  | 16 |
| STRING | String |  | 7 |
| RGBA | RGBA |  | 2 |
| SHADER | Shader |  | 3 |
| OBJECT | Object |  | 8 |
| IMAGE | Image |  | 9 |
| GEOMETRY | Geometry |  | 10 |
| COLLECTION | Collection |  | 11 |
| TEXTURE | Texture |  | 12 |
| MATERIAL | Material |  | 13 |
| MENU | Menu |  | 15 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `475c5c2ebf9c89accd8ef2ac758327d8a1b92580840621a516ae3ba1e479a474`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_nodetree.cc:11048](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_nodetree.cc#L11048) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_nodetree.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
