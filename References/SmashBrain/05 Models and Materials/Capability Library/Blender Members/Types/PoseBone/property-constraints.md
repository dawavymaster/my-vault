---
title: "bpy.types.PoseBone.constraints (property)"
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
symbol_key: "PoseBone:property:constraints"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "a26fd4d2d618748903b5733cfdbed682c96c6202bd5fa08807e38c0a17dd02e9"
source_json_path: "types.PoseBone.own_properties[0]"
---

# bpy.types.PoseBone.constraints (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/PoseBone.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Constraints that act on this pose channel

## Property metadata

- `identifier`: `"constraints"`
- `name`: `"Constraints"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Constraint"`
- `srna`: `"PoseBoneConstraints"`

## Recorded type relationships

- [constraints.fixed\_type → Constraint](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Constraint.md) · [documented own members](../Constraint/INDEX.md)
- [constraints.srna → PoseBoneConstraints](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/PoseBoneConstraints.md) · [documented own members](../PoseBoneConstraints/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `a26fd4d2d618748903b5733cfdbed682c96c6202bd5fa08807e38c0a17dd02e9`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_pose.cc:760](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_pose.cc#L760) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_pose.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
