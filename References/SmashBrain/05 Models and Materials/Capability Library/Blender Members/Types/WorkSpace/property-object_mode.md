---
title: "bpy.types.WorkSpace.object_mode (property)"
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
symbol_key: "WorkSpace:property:object_mode"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "3909777d20e25688e94f2617c0f68d0b1e27056bcbfdcb952be22a3cb453e3b2"
source_json_path: "types.WorkSpace.own_properties[3]"
---

# bpy.types.WorkSpace.object\_mode (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/WorkSpace.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Switch to this object mode when activating the workspace

## Property metadata

- `identifier`: `"object_mode"`
- `name`: `"Object Mode"`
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
- `default`: `"OBJECT"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| OBJECT | Object Mode |  | 0 |
| EDIT | Edit Mode |  | 1 |
| POSE | Pose Mode |  | 64 |
| SCULPT | Sculpt Mode |  | 2 |
| VERTEX\_PAINT | Vertex Paint |  | 4 |
| WEIGHT\_PAINT | Weight Paint |  | 8 |
| TEXTURE\_PAINT | Texture Paint |  | 16 |
| PARTICLE\_EDIT | Particle Edit |  | 32 |
| EDIT\_GPENCIL | Grease Pencil Edit Mode | Edit Grease Pencil Strokes | 128 |
| SCULPT\_GREASE\_PENCIL | Grease Pencil Sculpt Mode | Sculpt Grease Pencil Strokes | 512 |
| PAINT\_GREASE\_PENCIL | Grease Pencil Draw | Paint Grease Pencil Strokes | 256 |
| VERTEX\_GREASE\_PENCIL | Grease Pencil Vertex Paint | Grease Pencil Vertex Paint Strokes | 2048 |
| WEIGHT\_GREASE\_PENCIL | Grease Pencil Weight Paint | Grease Pencil Weight Paint Strokes | 1024 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `3909777d20e25688e94f2617c0f68d0b1e27056bcbfdcb952be22a3cb453e3b2`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_workspace.cc:427](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_workspace.cc#L427) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_workspace.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
