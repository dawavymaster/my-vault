---
title: "bpy.types.RigidBodyConstraint.limit_ang_x_lower (property)"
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
symbol_key: "RigidBodyConstraint:property:limit_ang_x_lower"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "6eca4de0ba18b77c2b0d195f8f6ab8542354289cbfcb22e0da680d2efda1d971"
source_json_path: "types.RigidBodyConstraint.own_properties[30]"
---

# bpy.types.RigidBodyConstraint.limit\_ang\_x\_lower (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/RigidBodyConstraint.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Lower limit of X axis rotation

## Property metadata

- `identifier`: `"limit_ang_x_lower"`
- `name`: `"Lower X Angle Limit"`
- `type`: `"FLOAT"`
- `subtype`: `"ANGLE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"ROTATION"`
- `hard_min`: `-6.2831854820251465`
- `hard_max`: `6.2831854820251465`
- `soft_min`: `-6.2831854820251465`
- `soft_max`: `6.2831854820251465`
- `step`: `10.0`
- `precision`: `3`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `-0.7853981852531433`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `6eca4de0ba18b77c2b0d195f8f6ab8542354289cbfcb22e0da680d2efda1d971`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_rigidbody.cc:1217](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_rigidbody.cc#L1217) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_rigidbody.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
