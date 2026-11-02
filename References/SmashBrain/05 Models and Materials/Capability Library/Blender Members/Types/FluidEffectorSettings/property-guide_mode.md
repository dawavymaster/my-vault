---
title: "bpy.types.FluidEffectorSettings.guide_mode (property)"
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
symbol_key: "FluidEffectorSettings:property:guide_mode"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "4f7684a43972ef76f569e53682093ce94db27f0500dfaa2d711970bb77c8c944"
source_json_path: "types.FluidEffectorSettings.own_properties[4]"
---

# bpy.types.FluidEffectorSettings.guide\_mode (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FluidEffectorSettings.md) · [Subject](../../Subjects/Physics%20and%20Simulation.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> How to create guiding velocities

## Property metadata

- `identifier`: `"guide_mode"`
- `name`: `"Guiding mode"`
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
- `default`: `"OVERRIDE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| MAXIMUM | Maximize | Compare velocities from previous frame with new velocities from current frame and keep the maximum | 0 |
| MINIMUM | Minimize | Compare velocities from previous frame with new velocities from current frame and keep the minimum | 1 |
| OVERRIDE | Override | Always write new guide velocities for every frame (each frame only contains current velocities from guiding objects) | 2 |
| AVERAGED | Averaged | Take average of velocities from previous frame and new velocities from current frame | 3 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `4f7684a43972ef76f569e53682093ce94db27f0500dfaa2d711970bb77c8c944`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_fluid.cc:2945](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_fluid.cc#L2945) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_fluid.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
