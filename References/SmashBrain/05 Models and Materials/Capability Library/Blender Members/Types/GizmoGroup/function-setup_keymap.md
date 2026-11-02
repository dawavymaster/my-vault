---
title: "bpy.types.GizmoGroup.setup_keymap (function)"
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
symbol_key: "GizmoGroup:function:setup_keymap"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "d7aec957df4521e4e38926d5e97f6e4343548afc3af69eef0a7106eb06b476c4"
source_json_path: "types.GizmoGroup.own_functions[1]"
---

# bpy.types.GizmoGroup.setup\_keymap (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GizmoGroup.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Initialize keymaps for this gizmo group, use fallback keymap when not present

## Function metadata

- `identifier`: `"setup_keymap"`
- `use_self`: `false`
- `use_self_type`: `false`
- `is_registered`: `true`
- `is_registered_optional`: `true`

## Parameters in recorded order

### 1. keyconfig — input

- `identifier`: `"keyconfig"`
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
- `fixed_type`: `"KeyConfig"`
- `srna`: `null`

### 2. keymap — output

- `identifier`: `"keymap"`
- `name`: `""`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"KeyMap"`
- `srna`: `null`

## Recorded type relationships

- [keyconfig.fixed\_type → KeyConfig](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyConfig.md) · [documented own members](../KeyConfig/INDEX.md)
- [keymap.fixed\_type → KeyMap](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMap.md) · [documented own members](../KeyMap/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `d7aec957df4521e4e38926d5e97f6e4343548afc3af69eef0a7106eb06b476c4`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm\_gizmo.cc:1342](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm_gizmo.cc#L1342) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm_gizmo.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
