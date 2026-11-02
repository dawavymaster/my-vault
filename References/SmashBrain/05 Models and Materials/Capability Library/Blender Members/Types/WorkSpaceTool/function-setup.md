---
title: "bpy.types.WorkSpaceTool.setup (function)"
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
symbol_key: "WorkSpaceTool:function:setup"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "23185a8834f5fbf75cfc5f8c56e6cbd2865337cebfafe83037b8ad49518b5c5e"
source_json_path: "types.WorkSpaceTool.own_functions[0]"
---

# bpy.types.WorkSpaceTool.setup (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/WorkSpaceTool.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Set the tool settings

## Function metadata

- `identifier`: `"setup"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. idname — input

- `identifier`: `"idname"`
- `name`: `"Identifier"`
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
- `default`: `""`

### 2. cursor — input

- `identifier`: `"cursor"`
- `name`: `"cursor"`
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
- `default`: `"DEFAULT"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| DEFAULT | Default |  | 1 |
| NONE | None |  | 37 |
| WAIT | Wait |  | 3 |
| CROSSHAIR | Crosshair |  | 5 |
| MOVE\_X | Move-X |  | 21 |
| MOVE\_Y | Move-Y |  | 22 |
| KNIFE | Knife |  | 15 |
| TEXT | Text |  | 2 |
| PAINT\_BRUSH | Paint Brush |  | 17 |
| PAINT\_CROSS | Paint Cross |  | 12 |
| DOT | Dot Cursor |  | 13 |
| ERASER | Eraser |  | 18 |
| HAND | Open Hand |  | 8 |
| HAND\_POINT | Pointing Hand |  | 10 |
| HAND\_CLOSED | Closed Hand |  | 9 |
| SCROLL\_X | Scroll-X |  | 34 |
| SCROLL\_Y | Scroll-Y |  | 33 |
| SCROLL\_XY | Scroll-XY |  | 32 |
| EYEDROPPER | Eyedropper |  | 19 |
| PICK\_AREA | Pick Area |  | 39 |
| STOP | Stop |  | 4 |
| COPY | Copy |  | 6 |
| CROSS | Cross |  | 11 |
| MUTE | Mute |  | 38 |
| ZOOM\_IN | Zoom In |  | 35 |
| ZOOM\_OUT | Zoom Out |  | 36 |

### 3. keymap — input

- `identifier`: `"keymap"`
- `name`: `"Key Map"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `""`

### 4. gizmo\_group — input

- `identifier`: `"gizmo_group"`
- `name`: `"Gizmo Group"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `""`

### 5. brush\_type — input

> Limit this tool to a specific type of brush

- `identifier`: `"brush_type"`
- `name`: `"Brush Type"`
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
- `default`: `""`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|

No static enum items were exposed in this snapshot.

### 6. data\_block — input

- `identifier`: `"data_block"`
- `name`: `"Data Block"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `""`

### 7. operator — input

- `identifier`: `"operator"`
- `name`: `"Operator"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `""`

### 8. index — input

- `identifier`: `"index"`
- `name`: `"Index"`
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

### 9. options — input

- `identifier`: `"options"`
- `name`: `"Tool Options"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default_flag`: `[]`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| KEYMAP\_FALLBACK | Fallback |  | 1 |
| USE\_BRUSHES | Uses Brushes | Allow this tool to use brushes via the asset system | 2 |

### 10. idname\_fallback — input

- `identifier`: `"idname_fallback"`
- `name`: `"Fallback Identifier"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `""`

### 11. keymap\_fallback — input

- `identifier`: `"keymap_fallback"`
- `name`: `"Fallback Key Map"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `""`

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `23185a8834f5fbf75cfc5f8c56e6cbd2865337cebfafe83037b8ad49518b5c5e`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_workspace.cc:303](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_workspace.cc#L303) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_workspace.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
