---
title: "bpy.types.GizmoGroup.bl_region_type (property)"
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
symbol_key: "GizmoGroup:property:bl_region_type"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "869e70192a45a1435e762f1f29e776dd90818a3ea6066a5e3ae44b101542fbea"
source_json_path: "types.GizmoGroup.own_properties[3]"
---

# bpy.types.GizmoGroup.bl\_region\_type (property)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/GizmoGroup.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> The region where the panel is going to be used in

## Property metadata

- `identifier`: `"bl_region_type"`
- `name`: `"Region Type"`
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
- `default`: `"WINDOW"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| WINDOW | Window |  | 0 |
| HEADER | Header |  | 1 |
| CHANNELS | Channels |  | 2 |
| TEMPORARY | Temporary |  | 3 |
| UI | Sidebar |  | 4 |
| TOOLS | Tools |  | 5 |
| TOOL\_PROPS | Tool Properties |  | 6 |
| ASSET\_SHELF | Asset Shelf |  | 14 |
| ASSET\_SHELF\_HEADER | Asset Shelf Header |  | 15 |
| PREVIEW | Preview |  | 7 |
| HUD | Floating Region |  | 8 |
| NAVIGATION\_BAR | Navigation Bar |  | 9 |
| EXECUTE | Execute Buttons |  | 10 |
| FOOTER | Footer |  | 11 |
| TOOL\_HEADER | Tool Header |  | 12 |
| XR | XR |  | 13 |

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `869e70192a45a1435e762f1f29e776dd90818a3ea6066a5e3ae44b101542fbea`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm\_gizmo.cc:1342](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm_gizmo.cc#L1342) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm_gizmo.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
