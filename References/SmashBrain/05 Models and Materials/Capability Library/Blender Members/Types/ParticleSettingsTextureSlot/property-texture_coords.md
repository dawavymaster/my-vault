---
title: "bpy.types.ParticleSettingsTextureSlot.texture_coords (property)"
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
symbol_key: "ParticleSettingsTextureSlot:property:texture_coords"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "1eaa55decbfe3c9039da387efa641d0cb1bfd96aed071664f936dc071db24fb9"
source_json_path: "types.ParticleSettingsTextureSlot.own_properties[0]"
---

# bpy.types.ParticleSettingsTextureSlot.texture\_coords (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ParticleSettingsTextureSlot.md) · [Subject](../../Subjects/Physics%20and%20Simulation.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Texture coordinates used to map the texture onto the background

## Property metadata

- `identifier`: `"texture_coords"`
- `name`: `"Texture Coordinates"`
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
- `default`: `"UV"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| GLOBAL | Global | Use global coordinates for the texture coordinates | 8 |
| OBJECT | Object | Use linked object's coordinates for texture coordinates | 32 |
| UV | UV | Use UV coordinates for texture coordinates | 16 |
| ORCO | Generated | Use the original undeformed coordinates of the object | 1 |
| STRAND | Strand / Particle | Use normalized strand texture coordinate (1D) or particle age (X) and trail position (Y) | 8192 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `1eaa55decbfe3c9039da387efa641d0cb1bfd96aed071664f936dc071db24fb9`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_particle.cc:2201](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_particle.cc#L2201) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_particle.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
