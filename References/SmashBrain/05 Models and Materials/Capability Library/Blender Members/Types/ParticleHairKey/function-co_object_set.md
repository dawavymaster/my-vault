---
title: "bpy.types.ParticleHairKey.co_object_set (function)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "function"
symbol_key: "ParticleHairKey:function:co_object_set"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "9ddd06b442c5099532a9272af911b13bc03cd6048d6785ef8b55aff3f73daba3"
source_json_path: "types.ParticleHairKey.own_functions[1]"
---

# bpy.types.ParticleHairKey.co\_object\_set (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ParticleHairKey.md) · [Subject](../../Subjects/Physics%20and%20Simulation.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Set hairkey location with particle and modifier data

## Function metadata

- `identifier`: `"co_object_set"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. object — input

> Object

- `identifier`: `"object"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Object"`
- `srna`: `null`

### 2. modifier — input

> Particle modifier

- `identifier`: `"modifier"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"ParticleSystemModifier"`
- `srna`: `null`

### 3. particle — input

> hair particle

- `identifier`: `"particle"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Particle"`
- `srna`: `null`

### 4. co — input

> Specified hairkey location

- `identifier`: `"co"`
- `name`: `"Co"`
- `type`: `"FLOAT"`
- `subtype`: `"XYZ"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `-3.4028234663852886e+38`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `-10000.0`
- `soft_max`: `10000.0`
- `step`: `1.0`
- `precision`: `3`
- `default_array`: `[0.0,0.0,0.0]`
- `srna`: `null`
- `default`: `0.0`

## Recorded type relationships

- [object.fixed\_type → Object](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Object.md) · [documented own members](../Object/INDEX.md)
- [modifier.fixed\_type → ParticleSystemModifier](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ParticleSystemModifier.md) · [documented own members](../ParticleSystemModifier/INDEX.md)
- [particle.fixed\_type → Particle](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Particle.md) · [documented own members](../Particle/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `9ddd06b442c5099532a9272af911b13bc03cd6048d6785ef8b55aff3f73daba3`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_particle.cc:1718](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_particle.cc#L1718) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_particle.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
