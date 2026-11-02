---
title: "bpy.types.UILayout.prop_tabs_enum (function)"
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
symbol_key: "UILayout:function:prop_tabs_enum"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "335c2c348578bb5222fabe97023ce41988d6e5b0e719144c172b55a3b13d53ff"
source_json_path: "types.UILayout.own_functions[18]"
---

# bpy.types.UILayout.prop\_tabs\_enum (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/UILayout.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> prop\_tabs\_enum

## Function metadata

- `identifier`: `"prop_tabs_enum"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. data — input

> Data from which to take property

- `identifier`: `"data"`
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

### 2. property — input

> Identifier of property in data

- `identifier`: `"property"`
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

### 3. data\_highlight — input

> Data from which to take highlight property

- `identifier`: `"data_highlight"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"AnyType"`
- `srna`: `null`

### 4. property\_highlight — input

> Identifier of highlight property in data

- `identifier`: `"property_highlight"`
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

### 5. icon\_only — input

> Draw only icons in tabs, no text

- `identifier`: `"icon_only"`
- `name`: `""`
- `type`: `"BOOLEAN"`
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
- `default_array`: `[]`
- `srna`: `null`
- `default`: `false`

## Recorded type relationships

- data.fixed\_type → AnyType; [raw type record](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json) (`types.AnyType`)
- data\_highlight.fixed\_type → AnyType; [raw type record](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json) (`types.AnyType`)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `335c2c348578bb5222fabe97023ce41988d6e5b0e719144c172b55a3b13d53ff`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_ui.cc:1683](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_ui.cc#L1683) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_ui.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
