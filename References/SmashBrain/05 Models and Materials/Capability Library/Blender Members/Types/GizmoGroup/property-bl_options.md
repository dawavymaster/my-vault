---
title: "bpy.types.GizmoGroup.bl_options (property)"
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
symbol_key: "GizmoGroup:property:bl_options"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "fa6e5266f041c38df30a825cf4884154cdbaaeffb6ea9e05218771f2d511b87b"
source_json_path: "types.GizmoGroup.own_properties[5]"
---

# bpy.types.GizmoGroup.bl\_options (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GizmoGroup.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Options for this operator type

## Property metadata

- `identifier`: `"bl_options"`
- `name`: `"Options"`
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
- `default_flag`: `["3D"]`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| 3D | 3D | Use in 3D viewport | 1 |
| SCALE | Scale | Scale to respect zoom (otherwise zoom independent display size) | 2 |
| DEPTH\_3D | Depth 3D | Supports culled depth by other objects in the view | 4 |
| SELECT | Select | Supports selection | 8 |
| PERSISTENT | Persistent |  | 16 |
| SHOW\_MODAL\_ALL | Show Modal All | Show all while interacting, as well as this group when another is being interacted with | 32 |
| EXCLUDE\_MODAL | Exclude Modal | Show all except this group while interacting | 64 |
| TOOL\_INIT | Tool Init | Postpone running until tool operator run (when used with a tool) | 128 |
| TOOL\_FALLBACK\_KEYMAP | Use fallback tools keymap | Add fallback tools keymap to this gizmo type | 256 |
| VR\_REDRAWS | VR Redraws | The gizmos are made for use with virtual reality sessions and require special redraw management | 1024 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `fa6e5266f041c38df30a825cf4884154cdbaaeffb6ea9e05218771f2d511b87b`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm\_gizmo.cc:1342](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm_gizmo.cc#L1342) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm_gizmo.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
