---
title: "bpy.types.AttributeGroupGreasePencilDrawing.domain_size (function)"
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
symbol_key: "AttributeGroupGreasePencilDrawing:function:domain_size"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "4ec17a4f10d4aff17fbd8d256edaf5b8e2310019573cc24dd7648dc938c3dcaa"
source_json_path: "types.AttributeGroupGreasePencilDrawing.own_functions[2]"
---

# bpy.types.AttributeGroupGreasePencilDrawing.domain\_size (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/AttributeGroupGreasePencilDrawing.md) · [Subject](../../Subjects/Mesh%20and%20Geometry%20Data.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Get the size of a given domain

## Function metadata

- `identifier`: `"domain_size"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. domain — input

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

### 2. size — output

> Size of the domain

- `identifier`: `"size"`
- `name`: `"Size"`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `0`
- `hard_max`: `2147483647`
- `soft_min`: `0`
- `soft_max`: `2147483647`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `4ec17a4f10d4aff17fbd8d256edaf5b8e2310019573cc24dd7648dc938c3dcaa`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_attribute.cc:1718](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_attribute.cc#L1718) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_attribute.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
