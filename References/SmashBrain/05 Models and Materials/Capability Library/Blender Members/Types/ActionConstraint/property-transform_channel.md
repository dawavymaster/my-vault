---
title: "bpy.types.ActionConstraint.transform_channel (property)"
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
symbol_key: "ActionConstraint:property:transform_channel"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "1a0ad5a4ad3d88c814f2522fe375890ab5c1f48ec6ea49f78e7a283df4898351"
source_json_path: "types.ActionConstraint.own_properties[3]"
---

# bpy.types.ActionConstraint.transform\_channel (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ActionConstraint.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Transformation channel from the target that is used to key the Action

## Property metadata

- `identifier`: `"transform_channel"`
- `name`: `"Transform Channel"`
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
- `default`: `"ROTATION_X"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| LOCATION\_X | X Location |  | 20 |
| LOCATION\_Y | Y Location |  | 21 |
| LOCATION\_Z | Z Location |  | 22 |
| ROTATION\_X | X Rotation |  | 0 |
| ROTATION\_Y | Y Rotation |  | 1 |
| ROTATION\_Z | Z Rotation |  | 2 |
| SCALE\_X | X Scale |  | 10 |
| SCALE\_Y | Y Scale |  | 11 |
| SCALE\_Z | Z Scale |  | 12 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `1a0ad5a4ad3d88c814f2522fe375890ab5c1f48ec6ea49f78e7a283df4898351`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_constraint.cc:1954](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_constraint.cc#L1954) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_constraint.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
