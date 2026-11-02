---
title: "bpy.types.Brush.blend (property)"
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
symbol_key: "Brush:property:blend"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "ba3e7c2eaf1c0686c63d36c01c228c855a632e7c55425c4feaa9290ed8c589b0"
source_json_path: "types.Brush.own_properties[1]"
---

# bpy.types.Brush.blend (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Brush.md) · [Subject](../../Subjects/Materials%20Images%20and%20Textures.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Brush blending mode

## Property metadata

- `identifier`: `"blend"`
- `name`: `"Blending Mode"`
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
| MIX | Mix | Use Mix blending mode while painting | 0 |
| DARKEN | Darken | Use Darken blending mode while painting | 5 |
| MUL | Multiply | Use Multiply blending mode while painting | 3 |
| COLORBURN | Color Burn | Use Color Burn blending mode while painting | 10 |
| LINEARBURN | Linear Burn | Use Linear Burn blending mode while painting | 11 |
| LIGHTEN | Lighten | Use Lighten blending mode while painting | 4 |
| SCREEN | Screen | Use Screen blending mode while painting | 13 |
| COLORDODGE | Color Dodge | Use Color Dodge blending mode while painting | 12 |
| ADD | Add | Use Add blending mode while painting | 1 |
| OVERLAY | Overlay | Use Overlay blending mode while painting | 8 |
| SOFTLIGHT | Soft Light | Use Soft Light blending mode while painting | 14 |
| HARDLIGHT | Hard Light | Use Hard Light blending mode while painting | 9 |
| VIVIDLIGHT | Vivid Light | Use Vivid Light blending mode while painting | 16 |
| LINEARLIGHT | Linear Light | Use Linear Light blending mode while painting | 17 |
| PINLIGHT | Pin Light | Use Pin Light blending mode while painting | 15 |
| DIFFERENCE | Difference | Use Difference blending mode while painting | 18 |
| EXCLUSION | Exclusion | Use Exclusion blending mode while painting | 19 |
| SUB | Subtract | Use Subtract blending mode while painting | 2 |
| HUE | Hue | Use Hue blending mode while painting | 20 |
| SATURATION | Saturation | Use Saturation blending mode while painting | 21 |
| COLOR | Color | Use Color blending mode while painting | 23 |
| LUMINOSITY | Value | Use Value blending mode while painting | 22 |
| ERASE\_ALPHA | Erase Alpha | Erase alpha while painting | 6 |
| ADD\_ALPHA | Add Alpha | Add alpha while painting | 7 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `ba3e7c2eaf1c0686c63d36c01c228c855a632e7c55425c4feaa9290ed8c589b0`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_brush.cc:2550](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_brush.cc#L2550) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_brush.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
