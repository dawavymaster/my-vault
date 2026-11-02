---
title: "bpy.types.WorkSpaceTool.brush_type (property)"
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
symbol_key: "WorkSpaceTool:property:brush_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "d38b45cc8b157fdf1cbd63cc1639d7052278b472308d55e3eaa20efc2baca529"
source_json_path: "types.WorkSpaceTool.own_properties[8]"
---

# bpy.types.WorkSpaceTool.brush\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/WorkSpaceTool.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> If the tool uses brushes and is limited to a specific brush type, the identifier of the brush type

## Property metadata

- `identifier`: `"brush_type"`
- `name`: `"Brush Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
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
| DEFAULT | Default |  | 0 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `d38b45cc8b157fdf1cbd63cc1639d7052278b472308d55e3eaa20efc2baca529`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_workspace.cc:303](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_workspace.cc#L303) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_workspace.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
