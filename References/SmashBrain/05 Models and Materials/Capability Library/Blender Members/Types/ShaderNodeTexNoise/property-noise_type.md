---
title: "bpy.types.ShaderNodeTexNoise.noise_type (property)"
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
symbol_key: "ShaderNodeTexNoise:property:noise_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "c3209221dbd30ec27add570dbe7626f37ad37d9612e736f8ee3eeff0a6d2fbf4"
source_json_path: "types.ShaderNodeTexNoise.own_properties[3]"
---

# bpy.types.ShaderNodeTexNoise.noise\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ShaderNodeTexNoise.md) · [Subject](../../Subjects/Shader%20Nodes.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Type of the Noise texture

## Property metadata

- `identifier`: `"noise_type"`
- `name`: `"Type"`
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
- `default`: `"MULTIFRACTAL"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| MULTIFRACTAL | Multifractal | More uneven result (varies with location), more similar to a real terrain | 0 |
| RIDGED\_MULTIFRACTAL | Ridged Multifractal | Create sharp peaks | 3 |
| HYBRID\_MULTIFRACTAL | Hybrid Multifractal | Create peaks and valleys with different roughness values | 2 |
| FBM | fBM | The standard fractal Perlin noise | 1 |
| HETERO\_TERRAIN | Hetero Terrain | Similar to Hybrid Multifractal creates a heterogeneous terrain, but with the likeness of river channels | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `c3209221dbd30ec27add570dbe7626f37ad37d9612e736f8ee3eeff0a6d2fbf4`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
