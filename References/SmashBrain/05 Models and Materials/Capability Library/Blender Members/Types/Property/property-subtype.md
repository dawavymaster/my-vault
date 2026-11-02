---
title: "bpy.types.Property.subtype (property)"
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
symbol_key: "Property:property:subtype"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "d7293e49640355e4250f0babe3d070b600ba2ef343af240f207abeb69229eda7"
source_json_path: "types.Property.own_properties[5]"
---

# bpy.types.Property.subtype (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Property.md) · [Subject](../../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Semantic interpretation of the property

## Property metadata

- `identifier`: `"subtype"`
- `name`: `"Subtype"`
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
| FILE\_PATH | File Path |  | 1 |
| DIR\_PATH | Directory Path |  | 2 |
| FILE\_NAME | File Name |  | 3 |
| BYTE\_STRING | Byte String |  | 4 |
| PASSWORD | Password | A string that is displayed hidden ('\*\*\*\*\*\*\*\*') | 6 |
| PIXEL | Pixel | A distance on screen | 12 |
| UNSIGNED | Unsigned |  | 13 |
| PERCENTAGE | Percentage | A percentage between 0 and 100 | 14 |
| FACTOR | Factor | A factor between 0.0 and 1.0 | 15 |
| ANGLE | Angle | A rotational value specified in radians | 327696 |
| TIME | Time (Scene Relative) | Time specified in frames, converted to seconds based on scene frame rate | 393233 |
| TIME\_ABSOLUTE | Time (Absolute) | Time specified in seconds, independent of the scene | 458769 |
| DISTANCE | Distance | A distance between two points | 65554 |
| DISTANCE\_CAMERA | Camera Distance |  | 655379 |
| POWER | Power |  | 720938 |
| TEMPERATURE | Temperature |  | 786475 |
| WAVELENGTH | Wavelength |  | 852012 |
| COLOR\_TEMPERATURE | Color Temperature |  | 917549 |
| FREQUENCY | Frequency |  | 983086 |
| COLOR | Linear Color | Color in the linear space | 20 |
| TRANSLATION | Translation | Color in the gamma corrected space | 65557 |
| DIRECTION | Direction |  | 22 |
| VELOCITY | Velocity |  | 524311 |
| ACCELERATION | Acceleration |  | 589848 |
| MATRIX | Matrix |  | 25 |
| EULER | Euler Angles | Euler rotation angles in radians | 327706 |
| QUATERNION | Quaternion | Quaternion rotation (affects NLA blending) | 27 |
| AXISANGLE | Axis-Angle | Angle and axis to rotate around | 28 |
| XYZ | XYZ |  | 29 |
| XYZ\_LENGTH | XYZ Length |  | 65565 |
| COLOR\_GAMMA | Gamma-Corrected Color |  | 30 |
| COORDINATES | Coordinates |  | 31 |
| LAYER | Layer |  | 40 |
| LAYER\_MEMBER | Layer Member |  | 41 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `d7293e49640355e4250f0babe3d070b600ba2ef343af240f207abeb69229eda7`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_rna.cc:3142](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_rna.cc#L3142) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_rna.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
