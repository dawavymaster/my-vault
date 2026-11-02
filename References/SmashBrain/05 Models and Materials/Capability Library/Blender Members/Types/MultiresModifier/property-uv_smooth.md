---
title: "bpy.types.MultiresModifier.uv_smooth (property)"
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
symbol_key: "MultiresModifier:property:uv_smooth"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "ebaf23711df245efe1bc297f3e592a80deb87f8be53b9d0d69ca083b7c252e4a"
source_json_path: "types.MultiresModifier.own_properties[0]"
---

# bpy.types.MultiresModifier.uv\_smooth (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/MultiresModifier.md) · [Subject](../../Subjects/Modifiers.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Controls how smoothing is applied to UVs

## Property metadata

- `identifier`: `"uv_smooth"`
- `name`: `"UV Smooth"`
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
- `default`: `"PRESERVE_BOUNDARIES"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NONE | None | UVs are not smoothed, boundaries are kept sharp | 0 |
| PRESERVE\_CORNERS | Keep Corners | UVs are smoothed, corners on discontinuous boundary are kept sharp | 1 |
| PRESERVE\_CORNERS\_AND\_JUNCTIONS | Keep Corners, Junctions | UVs are smoothed, corners on discontinuous boundary and junctions of 3 or more regions are kept sharp | 2 |
| PRESERVE\_CORNERS\_JUNCTIONS\_AND\_CONCAVE | Keep Corners, Junctions, Concave | UVs are smoothed, corners on discontinuous boundary, junctions of 3 or more regions and darts and concave corners are kept sharp | 3 |
| PRESERVE\_BOUNDARIES | Keep Boundaries | UVs are smoothed, boundaries are kept sharp | 4 |
| SMOOTH\_ALL | All | UVs and boundaries are smoothed | 5 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `ebaf23711df245efe1bc297f3e592a80deb87f8be53b9d0d69ca083b7c252e4a`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_modifier.cc:2691](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_modifier.cc#L2691) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_modifier.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
