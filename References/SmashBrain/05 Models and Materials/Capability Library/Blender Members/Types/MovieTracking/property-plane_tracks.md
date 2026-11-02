---
title: "bpy.types.MovieTracking.plane_tracks (property)"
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
symbol_key: "MovieTracking:property:plane_tracks"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "481a442033455ad4fc0a69793f79db0f044bf958ba8bfb84ca490d0a4a026977"
source_json_path: "types.MovieTracking.own_properties[3]"
---

# bpy.types.MovieTracking.plane\_tracks (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MovieTracking.md) · [Subject](../../Subjects/Video%20Audio%20and%20Tracking.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Collection of plane tracks in this tracking data object. Deprecated, use objects\[name\].plane\_tracks

## Property metadata

- `identifier`: `"plane_tracks"`
- `name`: `"Plane Tracks"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"MovieTrackingPlaneTrack"`
- `srna`: `"MovieTrackingPlaneTracks"`

## Recorded type relationships

- [plane\_tracks.fixed\_type → MovieTrackingPlaneTrack](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MovieTrackingPlaneTrack.md) · [documented own members](../MovieTrackingPlaneTrack/INDEX.md)
- [plane\_tracks.srna → MovieTrackingPlaneTracks](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MovieTrackingPlaneTracks.md) · [documented own members](../MovieTrackingPlaneTracks/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `481a442033455ad4fc0a69793f79db0f044bf958ba8bfb84ca490d0a4a026977`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_tracking.cc:2569](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_tracking.cc#L2569) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_tracking.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
