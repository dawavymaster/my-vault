---
title: "bpy.types.ColorMapping.blend_type (property)"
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
symbol_key: "ColorMapping:property:blend_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "1c030a5c29155dde0d989f2c2b247901d9e75d2cbc39b9a115fe26371276c756"
source_json_path: "types.ColorMapping.own_properties[5]"
---

# bpy.types.ColorMapping.blend\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ColorMapping.md) · [Subject](../../Subjects/Materials%20Images%20and%20Textures.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Mode used to mix with texture output color

## Property metadata

- `identifier`: `"blend_type"`
- `name`: `"Blend Type"`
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
- `default`: `"MIX"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| MIX | Mix |  | 0 |
| DARKEN | Darken |  | 5 |
| MULTIPLY | Multiply |  | 1 |
| LIGHTEN | Lighten |  | 7 |
| SCREEN | Screen |  | 8 |
| ADD | Add |  | 2 |
| OVERLAY | Overlay |  | 9 |
| SOFT\_LIGHT | Soft Light |  | 15 |
| LINEAR\_LIGHT | Linear Light |  | 16 |
| DIFFERENCE | Difference |  | 6 |
| SUBTRACT | Subtract |  | 3 |
| DIVIDE | Divide |  | 4 |
| HUE | Hue |  | 10 |
| SATURATION | Saturation |  | 11 |
| COLOR | Color |  | 13 |
| VALUE | Value |  | 12 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `1c030a5c29155dde0d989f2c2b247901d9e75d2cbc39b9a115fe26371276c756`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_texture.cc:562](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_texture.cc#L562) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_texture.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
