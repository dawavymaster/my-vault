---
title: "bpy.types.ToolSettings.snap_elements (property)"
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
symbol_key: "ToolSettings:property:snap_elements"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "c9c056ed93ee3be39752495dcb6c5d322101bcceb291d9aa44abe27314612846"
source_json_path: "types.ToolSettings.own_properties[51]"
---

# bpy.types.ToolSettings.snap\_elements (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ToolSettings.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Type of element to snap to

## Property metadata

- `identifier`: `"snap_elements"`
- `name`: `"Snap Element"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default_flag`: `["INCREMENT"]`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| INCREMENT | Increment | Snap to increments | 256 |
| GRID | Grid | Snap to grid | 128 |
| VERTEX | Vertex | Snap to vertices | 5 |
| EDGE | Edge | Snap to edges | 16 |
| FACE | Face | Snap by projecting onto faces | 32 |
| VOLUME | Volume | Snap to volume | 64 |
| EDGE\_MIDPOINT | Edge Center | Snap to the middle of edges | 2 |
| EDGE\_PERPENDICULAR | Edge Perpendicular | Snap to the nearest point on an edge | 8 |
| FACE\_PROJECT | Face Project | Snap by projecting onto faces | 1024 |
| FACE\_NEAREST | Face Nearest | Snap to nearest point on faces | 512 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `c9c056ed93ee3be39752495dcb6c5d322101bcceb291d9aa44abe27314612846`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_scene.cc:3235](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L3235) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_scene.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
