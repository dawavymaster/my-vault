---
title: "bpy.types.GizmoGroup.bl_space_type (property)"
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
symbol_key: "GizmoGroup:property:bl_space_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "3feb829294091637235bffd656849b6ddc131d5cc4988e50de0ba028f507d265"
source_json_path: "types.GizmoGroup.own_properties[2]"
---

# bpy.types.GizmoGroup.bl\_space\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GizmoGroup.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> The space where the panel is going to be used in

## Property metadata

- `identifier`: `"bl_space_type"`
- `name`: `"Space Type"`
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
- `default`: `"EMPTY"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| EMPTY | Empty |  | 0 |
| VIEW\_3D | 3D Viewport | Manipulate objects in a 3D environment | 1 |
| IMAGE\_EDITOR | UV/Image Editor | View and edit images and UV Maps | 6 |
| NODE\_EDITOR | Node Editor | Editor for node-based shading and compositing tools | 16 |
| SEQUENCE\_EDITOR | Video Sequencer | Video editing tools | 8 |
| CLIP\_EDITOR | Movie Clip Editor | Motion tracking tools | 20 |
| DOPESHEET\_EDITOR | Dope Sheet | Adjust timing of keyframes | 12 |
| GRAPH\_EDITOR | Graph Editor | Edit drivers and keyframe interpolation | 2 |
| NLA\_EDITOR | Nonlinear Animation | Combine and layer Actions | 13 |
| TEXT\_EDITOR | Text Editor | Edit scripts and in-file documentation | 9 |
| CONSOLE | Python Console | Interactive programmatic console for advanced editing and script development | 18 |
| INFO | Info | Log of operations, warnings and error messages | 7 |
| TOPBAR | Top Bar | Global bar at the top of the screen for global per-window settings | 21 |
| STATUSBAR | Status Bar | Global bar at the bottom of the screen for general status information | 22 |
| OUTLINER | Outliner | Overview of scene graph and all available data-blocks | 3 |
| PROPERTIES | Properties | Edit properties of active object and related data-blocks | 4 |
| FILE\_BROWSER | File Browser | Browse for files and assets | 5 |
| SPREADSHEET | Spreadsheet | Explore geometry data in a table | 23 |
| PREFERENCES | Preferences | Edit persistent configuration settings | 19 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `3feb829294091637235bffd656849b6ddc131d5cc4988e50de0ba028f507d265`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm\_gizmo.cc:1342](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm_gizmo.cc#L1342) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm_gizmo.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
