---
title: "bpy.types.ToolSettings.proportional_edit_falloff (property)"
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
symbol_key: "ToolSettings:property:proportional_edit_falloff"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "b7c357b8c3330f45771cfe5d9e695a8062479f913cf65a40f1978bc131e1013f"
source_json_path: "types.ToolSettings.own_properties[29]"
---

# bpy.types.ToolSettings.proportional\_edit\_falloff (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/ToolSettings.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Falloff type for proportional editing mode

## Property metadata

- `identifier`: `"proportional_edit_falloff"`
- `name`: `"Proportional Editing Falloff"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"SMOOTH"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| SMOOTH | Smooth | Smooth falloff | 0 |
| SPHERE | Sphere | Spherical falloff | 1 |
| ROOT | Root | Root falloff | 2 |
| INVERSE\_SQUARE | Inverse Square | Inverse Square falloff | 7 |
| SHARP | Sharp | Sharp falloff | 3 |
| LINEAR | Linear | Linear falloff | 4 |
| CONSTANT | Constant | Constant falloff | 5 |
| RANDOM | Random | Random falloff | 6 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `b7c357b8c3330f45771cfe5d9e695a8062479f913cf65a40f1978bc131e1013f`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_scene.cc:3235](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L3235) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_scene.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
