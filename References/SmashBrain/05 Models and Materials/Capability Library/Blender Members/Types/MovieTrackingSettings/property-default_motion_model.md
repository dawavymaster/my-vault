---
title: "bpy.types.MovieTrackingSettings.default_motion_model (property)"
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
symbol_key: "MovieTrackingSettings:property:default_motion_model"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "524ca677fd60a06bd742c1b5291521a727eeb6c54ae30f2257c71653d80f764c"
source_json_path: "types.MovieTrackingSettings.own_properties[14]"
---

# bpy.types.MovieTrackingSettings.default\_motion\_model (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MovieTrackingSettings.md) · [Subject](../../Subjects/Video%20Audio%20and%20Tracking.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Default motion model to use for tracking

## Property metadata

- `identifier`: `"default_motion_model"`
- `name`: `"Motion Model"`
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
- `default`: `"Loc"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| Perspective | Perspective | Search for markers that are perspectively deformed (homography) between frames | 5 |
| Affine | Affine | Search for markers that are affine-deformed (t, r, k, and skew) between frames | 4 |
| LocRotScale | Location, Rotation &amp; Scale | Search for markers that are translated, rotated, and scaled between frames | 3 |
| LocScale | Location &amp; Scale | Search for markers that are translated and scaled between frames | 2 |
| LocRot | Location &amp; Rotation | Search for markers that are translated and rotated between frames | 1 |
| Loc | Location | Search for markers that are translated between frames | 0 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `524ca677fd60a06bd742c1b5291521a727eeb6c54ae30f2257c71653d80f764c`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_tracking.cc:929](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_tracking.cc#L929) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_tracking.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
