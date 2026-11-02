---
title: "bpy.types.AnimData.nla_tracks (property)"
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
symbol_key: "AnimData:property:nla_tracks"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "79b2dd1223059cafca8df1a7546c4c234d3ee72416e54aab664b3eba7b7bb5a3"
source_json_path: "types.AnimData.own_properties[0]"
---

# bpy.types.AnimData.nla\_tracks (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/AnimData.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> NLA Tracks (i.e. Animation Layers)

## Property metadata

- `identifier`: `"nla_tracks"`
- `name`: `"NLA Tracks"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"NlaTrack"`
- `srna`: `"NlaTracks"`

## Recorded type relationships

- [nla\_tracks.fixed\_type → NlaTrack](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NlaTrack.md) · [documented own members](../NlaTrack/INDEX.md)
- [nla\_tracks.srna → NlaTracks](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/NlaTracks.md) · [documented own members](../NlaTracks/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `79b2dd1223059cafca8df1a7546c4c234d3ee72416e54aab664b3eba7b7bb5a3`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_animation.cc:1619](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_animation.cc#L1619) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_animation.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
