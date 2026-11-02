---
title: "bpy.types.Window.cursor_modal_set (function)"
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
symbol_key: "Window:function:cursor_modal_set"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "16df1c809c5eaa995f8ff7fda0ee779960d7e19ee1bc8d1f88a3e3178e9fd54a"
source_json_path: "types.Window.own_functions[2]"
---

# bpy.types.Window.cursor\_modal\_set (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Window.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Set the cursor, so the previous cursor can be restored

## Function metadata

- `identifier`: `"cursor_modal_set"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. cursor — input

- `identifier`: `"cursor"`
- `name`: `"cursor"`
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

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `16df1c809c5eaa995f8ff7fda0ee779960d7e19ee1bc8d1f88a3e3178e9fd54a`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm.cc:2543](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2543) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
