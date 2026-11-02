---
title: "bpy.types.Node.color_tag (property)"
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
symbol_key: "Node:property:color_tag"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "45c9c7907bd37b1206cf4533ae80c7a23df8a42d1924cadb7fd6416a51f403d6"
source_json_path: "types.Node.own_properties[15]"
---

# bpy.types.Node.color\_tag (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Node.md) · [Subject](../../Subjects/Node%20Infrastructure.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Node header color tag

## Property metadata

- `identifier`: `"color_tag"`
- `name`: `"Color Tag"`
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
- `default`: `"NONE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NONE | None | Default color tag for new nodes and node groups | 0 |
| ATTRIBUTE | Attribute |  | 1 |
| COLOR | Color |  | 2 |
| CONVERTER | Converter |  | 3 |
| DISTORT | Distort |  | 4 |
| FILTER | Filter |  | 5 |
| GEOMETRY | Geometry |  | 6 |
| INPUT | Input |  | 7 |
| MATTE | Matte |  | 8 |
| OUTPUT | Output |  | 9 |
| SCRIPT | Script |  | 10 |
| SHADER | Shader |  | 11 |
| TEXTURE | Texture |  | 12 |
| VECTOR | Vector |  | 13 |
| PATTERN | Pattern |  | 14 |
| INTERFACE | Interface |  | 15 |
| GROUP | Group |  | 16 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `45c9c7907bd37b1206cf4533ae80c7a23df8a42d1924cadb7fd6416a51f403d6`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_nodetree.cc:11200](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_nodetree.cc#L11200) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_nodetree.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
