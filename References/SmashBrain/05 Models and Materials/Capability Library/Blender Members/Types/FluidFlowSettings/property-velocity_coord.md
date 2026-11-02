---
title: "bpy.types.FluidFlowSettings.velocity_coord (property)"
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
symbol_key: "FluidFlowSettings:property:velocity_coord"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "d892e6bf820be22e52d489cd80c3eccb9a9a4f2fea19dcb86e9415ce4bf6f285"
source_json_path: "types.FluidFlowSettings.own_properties[13]"
---

# bpy.types.FluidFlowSettings.velocity\_coord (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FluidFlowSettings.md) · [Subject](../../Subjects/Physics%20and%20Simulation.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Additional initial velocity in X, Y and Z direction (added to source velocity)

## Property metadata

- `identifier`: `"velocity_coord"`
- `name`: `"Initial"`
- `type`: `"FLOAT"`
- `subtype`: `"VELOCITY"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3,0,0]`
- `unit`: `"VELOCITY"`
- `hard_min`: `-1000.0999755859375`
- `hard_max`: `1000.0999755859375`
- `soft_min`: `-1000.0999755859375`
- `soft_max`: `1000.0999755859375`
- `step`: `10.0`
- `precision`: `3`
- `default_array`: `[0.0,0.0,0.0]`
- `srna`: `null`
- `default`: `0.0`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `d892e6bf820be22e52d489cd80c3eccb9a9a4f2fea19dcb86e9415ce4bf6f285`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_fluid.cc:2702](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_fluid.cc#L2702) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_fluid.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
