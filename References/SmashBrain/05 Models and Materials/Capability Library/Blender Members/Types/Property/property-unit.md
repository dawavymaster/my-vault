---
title: "bpy.types.Property.unit (property)"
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
symbol_key: "Property:property:unit"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "64870973f7e43afba7fffafba6c2e4156c909dd842445187a12bf7d4053def81"
source_json_path: "types.Property.own_properties[7]"
---

# bpy.types.Property.unit (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Property.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Type of units for this property

## Property metadata

- `identifier`: `"unit"`
- `name`: `"Unit"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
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
| LENGTH | Length |  | 65536 |
| AREA | Area |  | 131072 |
| VOLUME | Volume |  | 196608 |
| ROTATION | Rotation |  | 327680 |
| TIME | Time (Scene Relative) |  | 393216 |
| TIME\_ABSOLUTE | Time (Absolute) |  | 458752 |
| VELOCITY | Velocity |  | 524288 |
| ACCELERATION | Acceleration |  | 589824 |
| MASS | Mass |  | 262144 |
| CAMERA | Camera |  | 655360 |
| POWER | Power |  | 720896 |
| TEMPERATURE | Temperature |  | 786432 |
| WAVELENGTH | Wavelength |  | 851968 |
| COLOR\_TEMPERATURE | Color Temperature |  | 917504 |
| FREQUENCY | Frequency |  | 983040 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `64870973f7e43afba7fffafba6c2e4156c909dd842445187a12bf7d4053def81`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_rna.cc:3142](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_rna.cc#L3142) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_rna.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
