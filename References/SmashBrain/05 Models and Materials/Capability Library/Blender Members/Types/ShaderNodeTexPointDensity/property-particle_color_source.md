---
title: "bpy.types.ShaderNodeTexPointDensity.particle_color_source (property)"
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
symbol_key: "ShaderNodeTexPointDensity:property:particle_color_source"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "2fb90fb179ab57a2e985d8696e514afbb3032b0a6f235148af6aab3ef99bcb12"
source_json_path: "types.ShaderNodeTexPointDensity.own_properties[7]"
---

# bpy.types.ShaderNodeTexPointDensity.particle\_color\_source (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ShaderNodeTexPointDensity.md) · [Subject](../../Subjects/Shader%20Nodes.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Data to derive color results from

## Property metadata

- `identifier`: `"particle_color_source"`
- `name`: `"Color Source"`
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
- `default`: `"PARTICLE_AGE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| PARTICLE\_AGE | Particle Age | Lifetime mapped as 0.0 to 1.0 intensity | 1 |
| PARTICLE\_SPEED | Particle Speed | Particle speed (absolute magnitude of velocity) mapped as 0.0 to 1.0 intensity | 2 |
| PARTICLE\_VELOCITY | Particle Velocity | XYZ velocity mapped to RGB colors | 3 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `2fb90fb179ab57a2e985d8696e514afbb3032b0a6f235148af6aab3ef99bcb12`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
