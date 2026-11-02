---
title: "bpy.types.UILayout.template_asset_view (function)"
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
symbol_key: "UILayout:function:template_asset_view"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "997c5345caf33f39f225703c08edb38ac8fa01e439fb6161f8fe838bc1d36b96"
source_json_path: "types.UILayout.own_functions[101]"
---

# bpy.types.UILayout.template\_asset\_view (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/UILayout.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Item. A scrollable list of assets in a grid view

## Function metadata

- `identifier`: `"template_asset_view"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. list\_id — input

> Identifier of this asset view. Necessary to tell apart different asset views and to identify an asset view read from a .blend

- `identifier`: `"list_id"`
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
- `default`: `""`

### 2. asset\_library\_dataptr — input

> Data from which to take the active asset library property

- `identifier`: `"asset_library_dataptr"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"AnyType"`
- `srna`: `null`

### 3. asset\_library\_propname — input

> Identifier of the asset library property

- `identifier`: `"asset_library_propname"`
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
- `default`: `""`

### 4. assets\_dataptr — input

> Data from which to take the asset list property

- `identifier`: `"assets_dataptr"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"AnyType"`
- `srna`: `null`

### 5. assets\_propname — input

> Identifier of the asset list property

- `identifier`: `"assets_propname"`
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
- `default`: `""`

### 6. active\_dataptr — input

> Data from which to take the integer property, index of the active item

- `identifier`: `"active_dataptr"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"AnyType"`
- `srna`: `null`

### 7. active\_propname — input

> Identifier of the integer property in active\_data, index of the active item

- `identifier`: `"active_propname"`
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
- `default`: `""`

### 8. filter\_id\_types — input

- `identifier`: `"filter_id_types"`
- `name`: `"filter_id_types"`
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

No static enum items were exposed in this snapshot.

### 9. display\_options — input

> Displaying options for the asset view

- `identifier`: `"display_options"`
- `name`: `""`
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
| NO\_NAMES |  | Do not display the name of each asset underneath preview images | 1 |
| NO\_FILTER |  | Do not display buttons for filtering the available assets | 2 |
| NO\_LIBRARY |  | Do not display buttons to choose or refresh an asset library | 4 |

### 10. activate\_operator — input

> Name of a custom operator to invoke when activating an item

- `identifier`: `"activate_operator"`
- `name`: `""`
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

### 11. activate\_operator\_properties — output

> Operator properties to fill in for the custom activate operator passed to the template

- `identifier`: `"activate_operator_properties"`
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
- `fixed_type`: `"OperatorProperties"`
- `srna`: `null`

### 12. drag\_operator — input

> Name of a custom operator to invoke when starting to drag an item. Never invoked together with the \`\`active\_operator\`\` (if set), it's either the drag or the activate one

- `identifier`: `"drag_operator"`
- `name`: `""`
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

### 13. drag\_operator\_properties — output

> Operator properties to fill in for the custom drag operator passed to the template

- `identifier`: `"drag_operator_properties"`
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
- `fixed_type`: `"OperatorProperties"`
- `srna`: `null`

## Recorded type relationships

- asset\_library\_dataptr.fixed\_type → AnyType; [raw type record](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json) (`types.AnyType`)
- assets\_dataptr.fixed\_type → AnyType; [raw type record](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json) (`types.AnyType`)
- active\_dataptr.fixed\_type → AnyType; [raw type record](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json) (`types.AnyType`)
- activate\_operator\_properties.fixed\_type → OperatorProperties; [raw type record](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json) (`types.OperatorProperties`)
- drag\_operator\_properties.fixed\_type → OperatorProperties; [raw type record](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json) (`types.OperatorProperties`)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `997c5345caf33f39f225703c08edb38ac8fa01e439fb6161f8fe838bc1d36b96`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_ui.cc:1683](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_ui.cc#L1683) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_ui.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
