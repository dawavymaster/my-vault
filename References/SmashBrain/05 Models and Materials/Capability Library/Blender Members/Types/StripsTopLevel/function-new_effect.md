---
title: "bpy.types.StripsTopLevel.new_effect (function)"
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
symbol_key: "StripsTopLevel:function:new_effect"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "12bbfc51a40c435ebc8a16501c099249d32a9941269190a01e6f689e690bf8bf"
source_json_path: "types.StripsTopLevel.own_functions[7]"
---

# bpy.types.StripsTopLevel.new\_effect (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/StripsTopLevel.md) · [Subject](../../Subjects/Video%20Audio%20and%20Tracking.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Add a new effect strip

## Function metadata

- `identifier`: `"new_effect"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. name — input

> Name for the new strip

- `identifier`: `"name"`
- `name`: `""`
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
- `default`: `"Name"`

### 2. type — input

> type for the new strip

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
- `default`: `"CROSS"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| CROSS | Cross |  | 8 |
| ADD | Add |  | 9 |
| SUBTRACT | Subtract |  | 10 |
| ALPHA\_OVER | Alpha Over |  | 11 |
| ALPHA\_UNDER | Alpha Under |  | 12 |
| GAMMA\_CROSS | Gamma Cross |  | 13 |
| MULTIPLY | Multiply |  | 14 |
| OVER\_DROP | Over Drop |  | 15 |
| WIPE | Wipe |  | 25 |
| GLOW | Glow |  | 26 |
| TRANSFORM | Transform |  | 27 |
| COLOR | Color |  | 28 |
| SPEED | Speed |  | 29 |
| MULTICAM | Multicam Selector |  | 30 |
| ADJUSTMENT | Adjustment Layer |  | 31 |
| GAUSSIAN\_BLUR | Gaussian Blur |  | 40 |
| TEXT | Text |  | 41 |
| COLORMIX | Color Mix |  | 42 |

### 3. channel — input

> The channel for the new strip

- `identifier`: `"channel"`
- `name`: `"Channel"`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `1`
- `hard_max`: `128`
- `soft_min`: `1`
- `soft_max`: `128`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0`

### 4. frame\_start — input

> The start frame for the new strip

- `identifier`: `"frame_start"`
- `name`: `""`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `-2147483648`
- `soft_max`: `2147483647`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0`

### 5. frame\_end — input

> The end frame for the new strip

- `identifier`: `"frame_end"`
- `name`: `""`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `-2147483648`
- `soft_max`: `2147483647`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0`

### 6. seq1 — input

> Strip 1 for effect

- `identifier`: `"seq1"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Strip"`
- `srna`: `null`

### 7. seq2 — input

> Strip 2 for effect

- `identifier`: `"seq2"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"Strip"`
- `srna`: `null`

### 8. sequence — output

> New Strip

- `identifier`: `"sequence"`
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
- `fixed_type`: `"Strip"`
- `srna`: `null`

## Recorded type relationships

- [seq1.fixed\_type → Strip](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Strip.md) · [documented own members](../Strip/INDEX.md)
- [seq2.fixed\_type → Strip](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Strip.md) · [documented own members](../Strip/INDEX.md)
- [sequence.fixed\_type → Strip](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Strip.md) · [documented own members](../Strip/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `12bbfc51a40c435ebc8a16501c099249d32a9941269190a01e6f689e690bf8bf`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_sequencer.cc:2362](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_sequencer.cc#L2362) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_sequencer.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
