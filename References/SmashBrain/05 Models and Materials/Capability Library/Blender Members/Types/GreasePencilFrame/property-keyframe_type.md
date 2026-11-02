---
title: "bpy.types.GreasePencilFrame.keyframe_type (property)"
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
symbol_key: "GreasePencilFrame:property:keyframe_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "c1c9cb08083cb1fa89b3b465c3af6ea332c5443f65a95d9113f972f8ed7d9678"
source_json_path: "types.GreasePencilFrame.own_properties[3]"
---

# bpy.types.GreasePencilFrame.keyframe\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilFrame.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Type of keyframe

## Property metadata

- `identifier`: `"keyframe_type"`
- `name`: `"Keyframe Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"KEYFRAME"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| KEYFRAME | Keyframe | Normal keyframe, e.g. for key poses | 0 |
| BREAKDOWN | Breakdown | A breakdown pose, e.g. for transitions between key poses | 2 |
| MOVING\_HOLD | Moving Hold | A keyframe that is part of a moving hold | 4 |
| EXTREME | Extreme | An 'extreme' pose, or some other purpose as needed | 1 |
| JITTER | Jitter | A filler or baked keyframe for keying on ones, or some other purpose as needed | 3 |
| GENERATED | Generated | A key generated automatically by a tool, not manually created | 5 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `c1c9cb08083cb1fa89b3b465c3af6ea332c5443f65a95d9113f972f8ed7d9678`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_grease\_pencil.cc:807](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_grease_pencil.cc#L807) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_grease_pencil.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
