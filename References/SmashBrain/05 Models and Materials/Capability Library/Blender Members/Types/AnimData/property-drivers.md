---
title: "bpy.types.AnimData.drivers (property)"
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
symbol_key: "AnimData:property:drivers"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "92e7d6619d723bab93086d0f2616c2d9d158a048323c1d46cf420ca7aa583521"
source_json_path: "types.AnimData.own_properties[6]"
---

# bpy.types.AnimData.drivers (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/AnimData.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> The Drivers/Expressions for this data-block

## Property metadata

- `identifier`: `"drivers"`
- `name`: `"Drivers"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"FCurve"`
- `srna`: `"AnimDataDrivers"`

## Recorded type relationships

- [drivers.fixed\_type → FCurve](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/FCurve.md) · [documented own members](../FCurve/INDEX.md)
- [drivers.srna → AnimDataDrivers](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/AnimDataDrivers.md) · [documented own members](../AnimDataDrivers/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `92e7d6619d723bab93086d0f2616c2d9d158a048323c1d46cf420ca7aa583521`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_animation.cc:1619](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_animation.cc#L1619) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_animation.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
