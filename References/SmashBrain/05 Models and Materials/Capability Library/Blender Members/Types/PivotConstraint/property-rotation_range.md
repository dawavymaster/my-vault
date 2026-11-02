---
title: "bpy.types.PivotConstraint.rotation_range (property)"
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
symbol_key: "PivotConstraint:property:rotation_range"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "71b609c1103add35da9feb1cbfc71297a846a4291f245ec3e42a06d5483979f2"
source_json_path: "types.PivotConstraint.own_properties[6]"
---

# bpy.types.PivotConstraint.rotation\_range (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/PivotConstraint.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Rotation range on which pivoting should occur

## Property metadata

- `identifier`: `"rotation_range"`
- `name`: `"Enabled Rotation Range"`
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
- `default`: `"NX"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ALWAYS\_ACTIVE | Always | Use the pivot point in every rotation | -1 |
| NX | -X Rotation | Use the pivot point in the negative rotation range around the X-axis | 0 |
| NY | -Y Rotation | Use the pivot point in the negative rotation range around the Y-axis | 1 |
| NZ | -Z Rotation | Use the pivot point in the negative rotation range around the Z-axis | 2 |
| X | X Rotation | Use the pivot point in the positive rotation range around the X-axis | 3 |
| Y | Y Rotation | Use the pivot point in the positive rotation range around the Y-axis | 4 |
| Z | Z Rotation | Use the pivot point in the positive rotation range around the Z-axis | 5 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `71b609c1103add35da9feb1cbfc71297a846a4291f245ec3e42a06d5483979f2`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_constraint.cc:3405](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_constraint.cc#L3405) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_constraint.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
