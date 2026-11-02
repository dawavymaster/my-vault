---
title: "bpy.types.MovieTrackingPlaneMarkers.find_frame (function)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "function"
symbol_key: "MovieTrackingPlaneMarkers:function:find_frame"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "96227363901852e8b7c8b073b1df1cf4a41b67b17276b00f86a375e68a29ee8f"
source_json_path: "types.MovieTrackingPlaneMarkers.own_functions[0]"
---

# bpy.types.MovieTrackingPlaneMarkers.find\_frame (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MovieTrackingPlaneMarkers.md) · [Subject](../../Subjects/Video%20Audio%20and%20Tracking.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Get plane marker for specified frame

## Function metadata

- `identifier`: `"find_frame"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. frame — input

> Frame number to find marker for

- `identifier`: `"frame"`
- `name`: `"Frame"`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `0`
- `hard_max`: `1048574`
- `soft_min`: `0`
- `soft_max`: `1048574`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `1`

### 2. exact — input

> Get plane marker at exact frame number rather than get estimated marker

- `identifier`: `"exact"`
- `name`: `"Exact"`
- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `true`

### 3. plane\_marker — output

> Plane marker for specified frame

- `identifier`: `"plane_marker"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"MovieTrackingPlaneMarker"`
- `srna`: `null`

## Recorded type relationships

- [plane\_marker.fixed\_type → MovieTrackingPlaneMarker](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MovieTrackingPlaneMarker.md) · [documented own members](../MovieTrackingPlaneMarker/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `96227363901852e8b7c8b073b1df1cf4a41b67b17276b00f86a375e68a29ee8f`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_tracking.cc:1792](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_tracking.cc#L1792) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_tracking.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
