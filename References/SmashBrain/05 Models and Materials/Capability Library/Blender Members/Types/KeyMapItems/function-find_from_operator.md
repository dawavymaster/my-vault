---
title: "bpy.types.KeyMapItems.find_from_operator (function)"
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
symbol_key: "KeyMapItems:function:find_from_operator"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "c09f15440b6533ea5845cd95f990d9f050e3df7285fc861374baca4616727ba0"
source_json_path: "types.KeyMapItems.own_functions[5]"
---

# bpy.types.KeyMapItems.find\_from\_operator (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMapItems.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> find\_from\_operator

## Function metadata

- `identifier`: `"find_from_operator"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. idname — input

- `identifier`: `"idname"`
- `name`: `"Operator Identifier"`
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

### 2. properties — input

- `identifier`: `"properties"`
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
- `fixed_type`: `"OperatorProperties"`
- `srna`: `null`

### 3. include — input

- `identifier`: `"include"`
- `name`: `"Include"`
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
- `default_flag`: `["ACTIONZONE","KEYBOARD","MOUSE","NDOF"]`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| KEYBOARD\_MODIFIER | Keyboard Modifier |  | 1 |
| KEYBOARD | Keyboard |  | 2 |
| MOUSE\_WHEEL | Mouse Wheel |  | 4 |
| MOUSE\_GESTURE | Mouse Gesture |  | 8 |
| MOUSE\_BUTTON | Mouse Button |  | 16 |
| MOUSE | Mouse |  | 32 |
| NDOF | NDOF |  | 64 |
| ACTIONZONE | Action Zone |  | 128 |

### 4. exclude — input

- `identifier`: `"exclude"`
- `name`: `"Exclude"`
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
| KEYBOARD\_MODIFIER | Keyboard Modifier |  | 1 |
| KEYBOARD | Keyboard |  | 2 |
| MOUSE\_WHEEL | Mouse Wheel |  | 4 |
| MOUSE\_GESTURE | Mouse Gesture |  | 8 |
| MOUSE\_BUTTON | Mouse Button |  | 16 |
| MOUSE | Mouse |  | 32 |
| NDOF | NDOF |  | 64 |
| ACTIONZONE | Action Zone |  | 128 |

### 5. item — output

- `identifier`: `"item"`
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
- `fixed_type`: `"KeyMapItem"`
- `srna`: `null`

## Recorded type relationships

- properties.fixed\_type → OperatorProperties; [raw type record](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json) (`types.OperatorProperties`)
- [item.fixed\_type → KeyMapItem](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMapItem.md) · [documented own members](../KeyMapItem/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `c09f15440b6533ea5845cd95f990d9f050e3df7285fc861374baca4616727ba0`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm.cc:2737](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2737) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
