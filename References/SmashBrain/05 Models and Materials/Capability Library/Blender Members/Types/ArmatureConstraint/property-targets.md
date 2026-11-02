---
title: "bpy.types.ArmatureConstraint.targets (property)"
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
symbol_key: "ArmatureConstraint:property:targets"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "517affce3fee77aa3b2c87e0abf163f9c7102a9b91213d2caeb10352fb7f5f56"
source_json_path: "types.ArmatureConstraint.own_properties[0]"
---

# bpy.types.ArmatureConstraint.targets (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ArmatureConstraint.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Target Bones

## Property metadata

- `identifier`: `"targets"`
- `name`: `"Targets"`
- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"ConstraintTargetBone"`
- `srna`: `"ArmatureConstraintTargets"`

## Recorded type relationships

- [targets.fixed\_type → ConstraintTargetBone](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ConstraintTargetBone.md) · [documented own members](../ConstraintTargetBone/INDEX.md)
- [targets.srna → ArmatureConstraintTargets](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ArmatureConstraintTargets.md) · [documented own members](../ArmatureConstraintTargets/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `517affce3fee77aa3b2c87e0abf163f9c7102a9b91213d2caeb10352fb7f5f56`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_constraint.cc:1250](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_constraint.cc#L1250) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_constraint.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
