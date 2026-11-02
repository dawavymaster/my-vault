---
title: "bpy.types.KeyConfigurations.find_item_from_operator (function)"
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
symbol_key: "KeyConfigurations:function:find_item_from_operator"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "9707d2d05ffcd6ac4e74c4232917344ae46f66fd6fc59f32a012e3114f00e3e0"
source_json_path: "types.KeyConfigurations.own_functions[2]"
---

# bpy.types.KeyConfigurations.find\_item\_from\_operator (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyConfigurations.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> find\_item\_from\_operator

## Function metadata

- `identifier`: `"find_item_from_operator"`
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

### 2. context — input

- `identifier`: `"context"`
- `name`: `"context"`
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
- `default`: `"INVOKE_DEFAULT"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| INVOKE\_DEFAULT | Invoke Default |  | 0 |
| INVOKE\_REGION\_WIN | Invoke Region Window |  | 1 |
| INVOKE\_REGION\_CHANNELS | Invoke Region Channels |  | 2 |
| INVOKE\_REGION\_PREVIEW | Invoke Region Preview |  | 3 |
| INVOKE\_AREA | Invoke Area |  | 4 |
| INVOKE\_SCREEN | Invoke Screen |  | 5 |
| EXEC\_DEFAULT | Exec Default |  | 6 |
| EXEC\_REGION\_WIN | Exec Region Window |  | 7 |
| EXEC\_REGION\_CHANNELS | Exec Region Channels |  | 8 |
| EXEC\_REGION\_PREVIEW | Exec Region Preview |  | 9 |
| EXEC\_AREA | Exec Area |  | 10 |
| EXEC\_SCREEN | Exec Screen |  | 11 |

### 3. properties — input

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

### 4. include — input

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

### 5. exclude — input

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

### 6. keymap — output

- `identifier`: `"keymap"`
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
- `fixed_type`: `"KeyMap"`
- `srna`: `null`

### 7. item — output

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
- [keymap.fixed\_type → KeyMap](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMap.md) · [documented own members](../KeyMap/INDEX.md)
- [item.fixed\_type → KeyMapItem](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMapItem.md) · [documented own members](../KeyMapItem/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `9707d2d05ffcd6ac4e74c4232917344ae46f66fd6fc59f32a012e3114f00e3e0`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm.cc:2639](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2639) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
