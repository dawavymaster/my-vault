---
title: "bpy.types.FreestyleLineStyle.sort_key (property)"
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
symbol_key: "FreestyleLineStyle:property:sort_key"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "e00e46ff9374bff10321689a946bdd4ddc4328fbd1fcab415b45a28f51acc024"
source_json_path: "types.FreestyleLineStyle.own_properties[38]"
---

# bpy.types.FreestyleLineStyle.sort\_key (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FreestyleLineStyle.md) · [Subject](../../Subjects/Rendering%20Camera%20and%20Lighting.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Select the sort key to determine the stacking order of chains

## Property metadata

- `identifier`: `"sort_key"`
- `name`: `"Sort Key"`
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
- `default`: `"DISTANCE_FROM_CAMERA"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| DISTANCE\_FROM\_CAMERA | Distance from Camera | Sort by distance from camera (closer lines lie on top of further lines) | 1 |
| 2D\_LENGTH | 2D Length | Sort by curvilinear 2D length (longer lines lie on top of shorter lines) | 2 |
| PROJECTED\_X | Projected X | Sort by the projected X value in the image coordinate system | 3 |
| PROJECTED\_Y | Projected Y | Sort by the projected Y value in the image coordinate system | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `e00e46ff9374bff10321689a946bdd4ddc4328fbd1fcab415b45a28f51acc024`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_linestyle.cc:1871](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_linestyle.cc#L1871) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_linestyle.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
