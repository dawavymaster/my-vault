---
title: "bpy.types.GeometryNodeAttributeStatistic.data_type (property)"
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
symbol_key: "GeometryNodeAttributeStatistic:property:data_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "c7ebb1a5da003a82d62449b210d061d67d260025df583ae7412b0612dc827c77"
source_json_path: "types.GeometryNodeAttributeStatistic.own_properties[0]"
---

# bpy.types.GeometryNodeAttributeStatistic.data\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GeometryNodeAttributeStatistic.md) · [Subject](../../Subjects/Geometry%20Nodes.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> The data type the attribute is converted to before calculating the results

## Property metadata

- `identifier`: `"data_type"`
- `name`: `"Data Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"FLOAT"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| FLOAT | Float | Floating-point value | 10 |
| INT | Integer | 32-bit integer | 11 |
| FLOAT\_VECTOR | Vector | 3D vector with floating-point values | 48 |
| FLOAT\_COLOR | Color | RGBA color with 32-bit floating-point values | 47 |
| BYTE\_COLOR | Byte Color | RGBA color with 8-bit positive integer values | 17 |
| STRING | String | Text string | 12 |
| BOOLEAN | Boolean | True or false | 50 |
| FLOAT2 | 2D Vector | 2D vector with floating-point values | 49 |
| INT8 | 8-Bit Integer | Smaller integer with a range from -128 to 127 | 45 |
| INT16\_2D | 2D 16-Bit Integer Vector | 16-bit signed integer vector | 22 |
| INT32\_2D | 2D Integer Vector | 32-bit signed integer vector | 46 |
| QUATERNION | Quaternion | Floating point quaternion rotation | 52 |
| FLOAT4X4 | 4x4 Matrix | Floating point matrix | 20 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `c7ebb1a5da003a82d62449b210d061d67d260025df583ae7412b0612dc827c77`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

No literal owning-type declaration match was recorded. [Pinned source revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013) and the snapshot provide provenance; no exact C++ member location is claimed.

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
