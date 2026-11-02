---
title: "bpy.types.Operator.bl_cursor_pending (property)"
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
symbol_key: "Operator:property:bl_cursor_pending"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "aa9fc05996e8b6f218a4bfc71c75ba8679c0c170c91f67ea9c1d70d70abecd66"
source_json_path: "types.Operator.own_properties[9]"
---

# bpy.types.Operator.bl\_cursor\_pending (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Operator.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Cursor to use when waiting for the user to select a location to activate the operator (when \`\`bl\_options\`\` has \`\`DEPENDS\_ON\_CURSOR\`\` set)

## Property metadata

- `identifier`: `"bl_cursor_pending"`
- `name`: `"Idle Cursor"`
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

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `aa9fc05996e8b6f218a4bfc71c75ba8679c0c170c91f67ea9c1d70d70abecd66`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm.cc:2142](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2142) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
