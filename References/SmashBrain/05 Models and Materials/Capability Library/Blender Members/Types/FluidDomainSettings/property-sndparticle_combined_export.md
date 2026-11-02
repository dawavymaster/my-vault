---
title: "bpy.types.FluidDomainSettings.sndparticle_combined_export (property)"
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
symbol_key: "FluidDomainSettings:property:sndparticle_combined_export"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "5b995d3f36ff992c3964d8091c81dce1fbd23d2585dce80323f3dd0dd52c4a50"
source_json_path: "types.FluidDomainSettings.own_properties[86]"
---

# bpy.types.FluidDomainSettings.sndparticle\_combined\_export (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FluidDomainSettings.md) · [Subject](../../Subjects/Physics%20and%20Simulation.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Determines which particle systems are created from secondary particles

## Property metadata

- `identifier`: `"sndparticle_combined_export"`
- `name`: `"Combined Export"`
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
- `default`: `"OFF"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| OFF | Off | Create a separate particle system for every secondary particle type | 0 |
| SPRAY\_FOAM | Spray + Foam | Spray and foam particles are saved in the same particle system | 1 |
| SPRAY\_BUBBLES | Spray + Bubbles | Spray and bubble particles are saved in the same particle system | 2 |
| FOAM\_BUBBLES | Foam + Bubbles | Foam and bubbles particles are saved in the same particle system | 3 |
| SPRAY\_FOAM\_BUBBLES | Spray + Foam + Bubbles | Create one particle system that contains all three secondary particle types | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `5b995d3f36ff992c3964d8091c81dce1fbd23d2585dce80323f3dd0dd52c4a50`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_fluid.cc:1447](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_fluid.cc#L1447) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_fluid.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
