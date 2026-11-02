---
title: "bpy.types.AttributeGroupGreasePencilDrawing.new (function)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "function"
symbol_key: "AttributeGroupGreasePencilDrawing:function:new"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "1a33006c6da27c017659216b58280df7ce01f74abf9ed1f839d4b4df3381f271"
source_json_path: "types.AttributeGroupGreasePencilDrawing.own_functions[0]"
---

# bpy.types.AttributeGroupGreasePencilDrawing.new (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/AttributeGroupGreasePencilDrawing.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add attribute to geometry

## Function metadata

- `identifier`: `"new"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. name — input

> Name of geometry attribute

- `identifier`: `"name"`
- `name`: `"Name"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"Attribute"`

### 2. type — input

> Attribute type

- `identifier`: `"type"`
- `name`: `"Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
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

### 3. domain — input

> Type of element that attribute is stored on

- `identifier`: `"domain"`
- `name`: `"Domain"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"POINT"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| POINT | Point | Attribute on point | 0 |
| EDGE | Edge | Attribute on mesh edge | 1 |
| FACE | Face | Attribute on mesh faces | 2 |
| CORNER | Face Corner | Attribute on mesh face corner | 3 |
| CURVE | Spline | Attribute on spline | 4 |
| INSTANCE | Instance | Attribute on instance | 5 |
| LAYER | Layer | Attribute on Grease Pencil layer | 6 |

### 4. attribute — output

> New geometry attribute

- `identifier`: `"attribute"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Attribute"`
- `srna`: `null`

## Recorded type relationships

- [attribute.fixed\_type → Attribute](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Attribute.md) · [documented own members](../Attribute/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `1a33006c6da27c017659216b58280df7ce01f74abf9ed1f839d4b4df3381f271`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_attribute.cc:1718](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_attribute.cc#L1718) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_attribute.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
