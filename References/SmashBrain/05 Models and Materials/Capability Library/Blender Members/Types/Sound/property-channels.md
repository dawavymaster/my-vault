---
title: "bpy.types.Sound.channels (property)"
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
symbol_key: "Sound:property:channels"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "63f947cf022ecaca75d4da64fe4aee8b32d7c55c73d1c03ad4f2789a89fe4f23"
source_json_path: "types.Sound.own_properties[5]"
---

# bpy.types.Sound.channels (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Sound.md) · [Subject](../../Subjects/Video%20Audio%20and%20Tracking.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Definition of audio channels

## Property metadata

- `identifier`: `"channels"`
- `name`: `"Audio channels"`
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
- `default`: `"INVALID"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| INVALID | Invalid | Invalid | 0 |
| MONO | Mono | Mono | 1 |
| STEREO | Stereo | Stereo | 2 |
| STEREO\_LFE | Stereo LFE | Stereo FX | 3 |
| CHANNELS\_4 | 4 Channels | 4 Channels | 4 |
| CHANNELS\_5 | 5 Channels | 5 Channels | 5 |
| SURROUND\_51 | 5.1 Surround | 5.1 Surround | 6 |
| SURROUND\_61 | 6.1 Surround | 6.1 Surround | 7 |
| SURROUND\_71 | 7.1 Surround | 7.1 Surround | 8 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `63f947cf022ecaca75d4da64fe4aee8b32d7c55c73d1c03ad4f2789a89fe4f23`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_sound.cc:63](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_sound.cc#L63) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_sound.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
