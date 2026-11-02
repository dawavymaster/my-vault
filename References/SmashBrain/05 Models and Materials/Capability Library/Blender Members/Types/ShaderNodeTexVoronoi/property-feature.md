---
title: "bpy.types.ShaderNodeTexVoronoi.feature (property)"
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
symbol_key: "ShaderNodeTexVoronoi:property:feature"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "42849b60a32c91bde2108e1eacf1ab96363bb07acebc5ec7c22dbd3d22063a06"
source_json_path: "types.ShaderNodeTexVoronoi.own_properties[4]"
---

# bpy.types.ShaderNodeTexVoronoi.feature (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ShaderNodeTexVoronoi.md) · [Subject](../../Subjects/Shader%20Nodes.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> The Voronoi feature that the node will compute

## Property metadata

- `identifier`: `"feature"`
- `name`: `"Feature Output"`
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
- `default`: `"F1"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| F1 | F1 | Computes the distance to the closest point as well as its position and color | 0 |
| F2 | F2 | Computes the distance to the second closest point as well as its position and color | 1 |
| SMOOTH\_F1 | Smooth F1 | Smoothed version of F1. Weighted sum of neighbor voronoi cells. | 2 |
| DISTANCE\_TO\_EDGE | Distance to Edge | Computes the distance to the edge of the voronoi cell | 3 |
| N\_SPHERE\_RADIUS | N-Sphere Radius | Computes the radius of the n-sphere inscribed in the voronoi cell | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `42849b60a32c91bde2108e1eacf1ab96363bb07acebc5ec7c22dbd3d22063a06`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
