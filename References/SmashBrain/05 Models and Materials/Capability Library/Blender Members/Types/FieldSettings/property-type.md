---
title: "bpy.types.FieldSettings.type (property)"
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
symbol_key: "FieldSettings:property:type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "8595a02906b7c618518ceccd3133c9d696c584cea6c2a3f7fa5147d0506aa41a"
source_json_path: "types.FieldSettings.own_properties[0]"
---

# bpy.types.FieldSettings.type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FieldSettings.md) · [Subject](../../Subjects/Physics%20and%20Simulation.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Type of field

## Property metadata

- `identifier`: `"type"`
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
- `default`: `"NONE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NONE | None |  | 0 |
| BOID | Boid | Create a force that acts as a boid's predators or target | 10 |
| CHARGE | Charge | Spherical forcefield based on the charge of particles, only influences other charge force fields | 8 |
| GUIDE | Curve Guide | Create a force along a curve object | 5 |
| DRAG | Drag | Create a force that dampens motion | 12 |
| FLUID\_FLOW | Fluid Flow | Create a force based on fluid simulation velocities | 13 |
| FORCE | Force | Radial field toward the center of object | 1 |
| HARMONIC | Harmonic | The source of this force field is the zero point of a harmonic oscillator | 7 |
| LENNARDJ | Lennard-Jones | Forcefield based on the Lennard-Jones potential | 9 |
| MAGNET | Magnetic | Forcefield depends on the speed of the particles | 3 |
| TEXTURE | Texture | Force field based on a texture | 6 |
| TURBULENCE | Turbulence | Create turbulence with a noise field | 11 |
| VORTEX | Vortex | Spiraling force that twists the force object's local Z axis | 2 |
| WIND | Wind | Constant force along the force object's local Z axis | 4 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `8595a02906b7c618518ceccd3133c9d696c584cea6c2a3f7fa5147d0506aa41a`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_object\_force.cc:1492](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_object_force.cc#L1492) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_object_force.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
