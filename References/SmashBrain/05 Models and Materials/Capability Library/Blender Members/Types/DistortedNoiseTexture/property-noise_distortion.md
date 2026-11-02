---
title: "bpy.types.DistortedNoiseTexture.noise_distortion (property)"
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
symbol_key: "DistortedNoiseTexture:property:noise_distortion"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "693584f2c86bb5dbbe49c577485fb930ea92b17e34bf3a5d713aac77ff3a33ab"
source_json_path: "types.DistortedNoiseTexture.own_properties[3]"
---

# bpy.types.DistortedNoiseTexture.noise\_distortion (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/DistortedNoiseTexture.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Noise basis for the distortion

## Property metadata

- `identifier`: `"noise_distortion"`
- `name`: `"Noise Distortion"`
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
- `default`: `"BLENDER_ORIGINAL"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| BLENDER\_ORIGINAL | Blender Original | Noise algorithm - Blender original: Smooth interpolated noise | 0 |
| ORIGINAL\_PERLIN | Original Perlin | Noise algorithm - Original Perlin: Smooth interpolated noise | 1 |
| IMPROVED\_PERLIN | Improved Perlin | Noise algorithm - Improved Perlin: Smooth interpolated noise | 2 |
| VORONOI\_F1 | Voronoi F1 | Noise algorithm - Voronoi F1: Returns distance to the closest feature point | 3 |
| VORONOI\_F2 | Voronoi F2 | Noise algorithm - Voronoi F2: Returns distance to the 2nd closest feature point | 4 |
| VORONOI\_F3 | Voronoi F3 | Noise algorithm - Voronoi F3: Returns distance to the 3rd closest feature point | 5 |
| VORONOI\_F4 | Voronoi F4 | Noise algorithm - Voronoi F4: Returns distance to the 4th closest feature point | 6 |
| VORONOI\_F2\_F1 | Voronoi F2-F1 | Noise algorithm - Voronoi F1-F2 | 7 |
| VORONOI\_CRACKLE | Voronoi Crackle | Noise algorithm - Voronoi Crackle: Voronoi tessellation with sharp edges | 8 |
| CELL\_NOISE | Cell Noise | Noise algorithm - Cell Noise: Square cell tessellation | 14 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `693584f2c86bb5dbbe49c577485fb930ea92b17e34bf3a5d713aac77ff3a33ab`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_texture.cc:1512](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_texture.cc#L1512) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_texture.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
