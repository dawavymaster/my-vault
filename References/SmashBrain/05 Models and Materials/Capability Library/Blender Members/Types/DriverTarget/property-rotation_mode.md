---
title: "bpy.types.DriverTarget.rotation_mode (property)"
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
symbol_key: "DriverTarget:property:rotation_mode"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "fd87158ec087311cced2ddb7ead68850f14299c4fab7979410e94cff87bf9431"
source_json_path: "types.DriverTarget.own_properties[5]"
---

# bpy.types.DriverTarget.rotation\_mode (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/DriverTarget.md) · [Subject](../../Subjects/Animation%20and%20Rigging.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Mode for calculating rotation channel values

## Property metadata

- `identifier`: `"rotation_mode"`
- `name`: `"Rotation Mode"`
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
- `default`: `"AUTO"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| AUTO | Auto Euler | Euler using the rotation order of the target | 0 |
| XYZ | XYZ Euler | Euler using the XYZ rotation order | 1 |
| XZY | XZY Euler | Euler using the XZY rotation order | 2 |
| YXZ | YXZ Euler | Euler using the YXZ rotation order | 3 |
| YZX | YZX Euler | Euler using the YZX rotation order | 4 |
| ZXY | ZXY Euler | Euler using the ZXY rotation order | 5 |
| ZYX | ZYX Euler | Euler using the ZYX rotation order | 6 |
| QUATERNION | Quaternion | Quaternion rotation | 7 |
| SWING\_TWIST\_X | Swing and X Twist | Decompose into a swing rotation to aim the X axis, followed by twist around it | 8 |
| SWING\_TWIST\_Y | Swing and Y Twist | Decompose into a swing rotation to aim the Y axis, followed by twist around it | 9 |
| SWING\_TWIST\_Z | Swing and Z Twist | Decompose into a swing rotation to aim the Z axis, followed by twist around it | 10 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `fd87158ec087311cced2ddb7ead68850f14299c4fab7979410e94cff87bf9431`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_fcurve.cc:1936](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_fcurve.cc#L1936) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_fcurve.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
