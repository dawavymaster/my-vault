---
title: "bpy.types.Strip.blend_type (property)"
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
symbol_key: "Strip:property:blend_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "cd0a6266b5f44cf8648096bb7a93df4e03496df7de22573d20f09fb08e8f9ad0"
source_json_path: "types.Strip.own_properties[16]"
---

# bpy.types.Strip.blend\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Strip.md) · [Subject](../../Subjects/Video%20Audio%20and%20Tracking.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Method for controlling how the strip combines with other strips

## Property metadata

- `identifier`: `"blend_type"`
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
- `default`: `"ALPHA_OVER"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| REPLACE | Replace |  | 0 |
| CROSS | Cross |  | 8 |
| DARKEN | Darken |  | 46 |
| MULTIPLY | Multiply |  | 14 |
| BURN | Color Burn |  | 47 |
| LINEAR\_BURN | Linear Burn |  | 48 |
| LIGHTEN | Lighten |  | 44 |
| SCREEN | Screen |  | 43 |
| DODGE | Color Dodge |  | 45 |
| ADD | Add |  | 9 |
| OVERLAY | Overlay |  | 49 |
| SOFT\_LIGHT | Soft Light |  | 51 |
| HARD\_LIGHT | Hard Light |  | 50 |
| VIVID\_LIGHT | Vivid Light |  | 54 |
| LINEAR\_LIGHT | Linear Light |  | 53 |
| PIN\_LIGHT | Pin Light |  | 52 |
| DIFFERENCE | Difference |  | 59 |
| EXCLUSION | Exclusion |  | 60 |
| SUBTRACT | Subtract |  | 10 |
| HUE | Hue |  | 55 |
| SATURATION | Saturation |  | 56 |
| COLOR | Color |  | 58 |
| VALUE | Value |  | 57 |
| ALPHA\_OVER | Alpha Over |  | 11 |
| ALPHA\_UNDER | Alpha Under |  | 12 |
| GAMMA\_CROSS | Gamma Cross |  | 13 |
| OVER\_DROP | Over Drop |  | 15 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `cd0a6266b5f44cf8648096bb7a93df4e03496df7de22573d20f09fb08e8f9ad0`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_sequencer.cc:2102](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_sequencer.cc#L2102) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_sequencer.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
