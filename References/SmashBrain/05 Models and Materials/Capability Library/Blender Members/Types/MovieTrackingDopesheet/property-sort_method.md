---
title: "bpy.types.MovieTrackingDopesheet.sort_method (property)"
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
symbol_key: "MovieTrackingDopesheet:property:sort_method"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "6e48f1c47a79ad221349ecf15e51abcbb3d75fec10568ea7162e15983d66b4ab"
source_json_path: "types.MovieTrackingDopesheet.own_properties[0]"
---

# bpy.types.MovieTrackingDopesheet.sort\_method (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MovieTrackingDopesheet.md) · [Subject](../../Subjects/Video%20Audio%20and%20Tracking.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Method to be used to sort channels in dopesheet view

## Property metadata

- `identifier`: `"sort_method"`
- `name`: `"Dopesheet Sort Field"`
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
- `default`: `"NAME"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NAME | Name | Sort channels by their names | 0 |
| LONGEST | Longest | Sort channels by longest tracked segment | 1 |
| TOTAL | Total | Sort channels by overall amount of tracked segments | 2 |
| AVERAGE\_ERROR | Average Error | Sort channels by average reprojection error of tracks after solve | 3 |
| START | Start Frame | Sort channels by first frame number | 4 |
| END | End Frame | Sort channels by last frame number | 5 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `6e48f1c47a79ad221349ecf15e51abcbb3d75fec10568ea7162e15983d66b4ab`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_tracking.cc:2514](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_tracking.cc#L2514) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_tracking.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
