---
title: "bpy.types.MovieTrackingPlaneTracks.active (property)"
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
symbol_key: "MovieTrackingPlaneTracks:property:active"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "ecd9fc8a5345c869b81b6f6a696dad282e403d006708f794f879da888614a6c8"
source_json_path: "types.MovieTrackingPlaneTracks.own_properties[0]"
---

# bpy.types.MovieTrackingPlaneTracks.active (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MovieTrackingPlaneTracks.md) · [Subject](../../Subjects/Video%20Audio%20and%20Tracking.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Active plane track in this tracking data object. Deprecated, use objects\[name\].plane\_tracks.active

## Property metadata

- `identifier`: `"active"`
- `name`: `"Active Plane Track"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"MovieTrackingPlaneTrack"`
- `srna`: `null`

## Recorded type relationships

- [active.fixed\_type → MovieTrackingPlaneTrack](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MovieTrackingPlaneTrack.md) · [documented own members](../MovieTrackingPlaneTrack/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `ecd9fc8a5345c869b81b6f6a696dad282e403d006708f794f879da888614a6c8`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_tracking.cc:2276](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_tracking.cc#L2276) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_tracking.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
