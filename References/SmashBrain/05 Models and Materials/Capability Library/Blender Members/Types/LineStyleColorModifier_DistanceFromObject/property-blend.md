---
title: "bpy.types.LineStyleColorModifier_DistanceFromObject.blend (property)"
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
symbol_key: "LineStyleColorModifier_DistanceFromObject:property:blend"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "4b629edd460f82ba06f45f43795dd280e7f540f371b6308e1d681423d45439f3"
source_json_path: "types.LineStyleColorModifier_DistanceFromObject.own_properties[1]"
---

# bpy.types.LineStyleColorModifier\_DistanceFromObject.blend (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/LineStyleColorModifier_DistanceFromObject.md) · [Subject](../../Subjects/Rendering%20Camera%20and%20Lighting.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Specify how the modifier value is blended into the base value

## Property metadata

- `identifier`: `"blend"`
- `name`: `"Blend"`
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
| DARKEN | Darken |  | 7 |
| MULTIPLY | Multiply |  | 2 |
| BURN | Color Burn |  | 11 |
| LIGHTEN | Lighten |  | 8 |
| SCREEN | Screen |  | 4 |
| DODGE | Color Dodge |  | 10 |
| ADD | Add |  | 1 |
| OVERLAY | Overlay |  | 9 |
| SOFT\_LIGHT | Soft Light |  | 16 |
| LINEAR\_LIGHT | Linear Light |  | 17 |
| DIFFERENCE | Difference |  | 6 |
| EXCLUSION | Exclusion |  | 18 |
| SUBTRACT | Subtract |  | 3 |
| DIVIDE | Divide |  | 5 |
| HUE | Hue |  | 12 |
| SATURATION | Saturation |  | 13 |
| COLOR | Color |  | 15 |
| VALUE | Value |  | 14 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `4b629edd460f82ba06f45f43795dd280e7f540f371b6308e1d681423d45439f3`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_linestyle.cc:883](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_linestyle.cc#L883) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_linestyle.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
