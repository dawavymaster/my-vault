---
title: "bpy.types.GreasePencilv3.onion_keyframe_type (property)"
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
symbol_key: "GreasePencilv3:property:onion_keyframe_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "42945746df9f1ac600912f236d8ff896dcb995b4ad49f9a4ded8944ace0348d9"
source_json_path: "types.GreasePencilv3.own_properties[14]"
---

# bpy.types.GreasePencilv3.onion\_keyframe\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GreasePencilv3.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Type of keyframe (for filtering)

## Property metadata

- `identifier`: `"onion_keyframe_type"`
- `name`: `"Filter by Type"`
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
- `default`: `"ALL"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ALL | All | Include all Keyframe types | 31 |
| KEYFRAME | Keyframe | Normal keyframe, e.g. for key poses | 1 |
| BREAKDOWN | Breakdown | A breakdown pose, e.g. for transitions between key poses | 4 |
| MOVING\_HOLD | Moving Hold | A keyframe that is part of a moving hold | 16 |
| EXTREME | Extreme | An 'extreme' pose, or some other purpose as needed | 2 |
| JITTER | Jitter | A filler or baked keyframe for keying on ones, or some other purpose as needed | 8 |
| GENERATED | Generated | A key generated automatically by a tool, not manually created | 5 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `42945746df9f1ac600912f236d8ff896dcb995b4ad49f9a4ded8944ace0348d9`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_grease\_pencil.cc:1469](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_grease_pencil.cc#L1469) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_grease_pencil.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
