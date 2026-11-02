---
title: "bpy.types.NodeTreeInterfaceSocket.attribute_domain (property)"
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
symbol_key: "NodeTreeInterfaceSocket:property:attribute_domain"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "9687179a06a13d87c4dd750d81ce7a683e6eaabf0bf779ae689385022b2d40be"
source_json_path: "types.NodeTreeInterfaceSocket.own_properties[10]"
---

# bpy.types.NodeTreeInterfaceSocket.attribute\_domain (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NodeTreeInterfaceSocket.md) · [Subject](../../Subjects/Node%20Infrastructure.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Attribute domain used by the geometry nodes modifier to create an attribute output

## Property metadata

- `identifier`: `"attribute_domain"`
- `name`: `"Attribute Domain"`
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
- `default`: `"POINT"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| POINT | Point | Attribute on point | 0 |
| EDGE | Edge | Attribute on mesh edge | 1 |
| FACE | Face | Attribute on mesh faces | 2 |
| CORNER | Face Corner | Attribute on mesh face corner | 3 |
| CURVE | Spline | Attribute on spline | 4 |
| INSTANCE | Instance | Attribute on instance | 5 |
| LAYER | Layer | Attribute on Grease Pencil layer | 6 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `9687179a06a13d87c4dd750d81ce7a683e6eaabf0bf779ae689385022b2d40be`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_node\_tree\_interface.cc:963](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_node_tree_interface.cc#L963) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_node_tree_interface.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
