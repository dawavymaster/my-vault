---
title: "bpy.types.LineStyleThicknessModifier_Material.material_attribute (property)"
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
symbol_key: "LineStyleThicknessModifier_Material:property:material_attribute"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "d1b5bf5790688e3df4776072b2d267aa27968b91d185b5309a4534850a18aaa4"
source_json_path: "types.LineStyleThicknessModifier_Material.own_properties[5]"
---

# bpy.types.LineStyleThicknessModifier\_Material.material\_attribute (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/LineStyleThicknessModifier_Material.md) · [Subject](../../Subjects/Rendering%20Camera%20and%20Lighting.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Specify which material attribute is used

## Property metadata

- `identifier`: `"material_attribute"`
- `name`: `"Material Attribute"`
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
- `default`: `"LINE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| LINE | Line Color |  | 11 |
| LINE\_R | Line Color Red |  | 12 |
| LINE\_G | Line Color Green |  | 13 |
| LINE\_B | Line Color Blue |  | 14 |
| LINE\_A | Line Color Alpha |  | 15 |
| DIFF | Diffuse Color |  | 1 |
| DIFF\_R | Diffuse Color Red |  | 2 |
| DIFF\_G | Diffuse Color Green |  | 3 |
| DIFF\_B | Diffuse Color Blue |  | 4 |
| SPEC | Specular Color |  | 5 |
| SPEC\_R | Specular Color Red |  | 6 |
| SPEC\_G | Specular Color Green |  | 7 |
| SPEC\_B | Specular Color Blue |  | 8 |
| SPEC\_HARD | Specular Hardness |  | 9 |
| ALPHA | Alpha Transparency |  | 10 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `d1b5bf5790688e3df4776072b2d267aa27968b91d185b5309a4534850a18aaa4`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_linestyle.cc:1138](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_linestyle.cc#L1138) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_linestyle.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
