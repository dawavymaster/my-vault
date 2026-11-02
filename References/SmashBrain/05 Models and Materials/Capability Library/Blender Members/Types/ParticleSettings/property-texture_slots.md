---
title: "bpy.types.ParticleSettings.texture_slots (property)"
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
symbol_key: "ParticleSettings:property:texture_slots"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "7a7f1835221a735da91dd805fd9ce2ca6ac05c1b8784a4161bb66db1460de471"
source_json_path: "types.ParticleSettings.own_properties[0]"
---

# bpy.types.ParticleSettings.texture\_slots (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ParticleSettings.md) · [Subject](../../Subjects/Physics%20and%20Simulation.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Texture slots defining the mapping and influence of textures

## Property metadata

- `identifier`: `"texture_slots"`
- `name`: `"Textures"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"ParticleSettingsTextureSlot"`
- `srna`: `"ParticleSettingsTextureSlots"`

## Recorded type relationships

- [texture\_slots.fixed\_type → ParticleSettingsTextureSlot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ParticleSettingsTextureSlot.md) · [documented own members](../ParticleSettingsTextureSlot/INDEX.md)
- [texture\_slots.srna → ParticleSettingsTextureSlots](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ParticleSettingsTextureSlots.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `7a7f1835221a735da91dd805fd9ce2ca6ac05c1b8784a4161bb66db1460de471`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_particle.cc:2502](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_particle.cc#L2502) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_particle.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
