---
title: "bpy.types.DataTransferModifier.vert_mapping (property)"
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
symbol_key: "DataTransferModifier:property:vert_mapping"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "52d7cefb0b55037623cffe7d2b4a305a536c11e65e3ad80811fc4d396cf70bf0"
source_json_path: "types.DataTransferModifier.own_properties[10]"
---

# bpy.types.DataTransferModifier.vert\_mapping (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/DataTransferModifier.md) · [Subject](../../Subjects/Modifiers.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Method used to map source vertices to destination ones

## Property metadata

- `identifier`: `"vert_mapping"`
- `name`: `"Vertex Mapping"`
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
- `default`: `"NEAREST"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| TOPOLOGY | Topology | Copy from identical topology meshes | 251658240 |
| NEAREST | Nearest Vertex | Copy from closest vertex | 16777488 |
| EDGE\_NEAREST | Nearest Edge Vertex | Copy from closest vertex of closest edge | 16777504 |
| EDGEINTERP\_NEAREST | Nearest Edge Interpolated | Copy from interpolated values of vertices from closest point on closest edge | 16778528 |
| POLY\_NEAREST | Nearest Face Vertex | Copy from closest vertex of closest face | 16777600 |
| POLYINTERP\_NEAREST | Nearest Face Interpolated | Copy from interpolated values of vertices from closest point on closest face | 16778624 |
| POLYINTERP\_VNORPROJ | Projected Face Interpolated | Copy from interpolated values of vertices from point on closest face hit by normal-projection | 16778880 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `52d7cefb0b55037623cffe7d2b4a305a536c11e65e3ad80811fc4d396cf70bf0`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_modifier.cc:7236](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_modifier.cc#L7236) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_modifier.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
