---
title: "bpy.types.UILayout.popover_group (function)"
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
symbol_key: "UILayout:function:popover_group"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "c730235bb8f79a3d673e2e847133ce65c1ce48e89696acdf20320e3d4e9bf792"
source_json_path: "types.UILayout.own_functions[30]"
---

# bpy.types.UILayout.popover\_group (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/UILayout.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> popover\_group

## Function metadata

- `identifier`: `"popover_group"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. space\_type — input

- `identifier`: `"space_type"`
- `name`: `"Space Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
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

### 2. region\_type — input

- `identifier`: `"region_type"`
- `name`: `"Region Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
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

### 3. context — input

> panel type context

- `identifier`: `"context"`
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

### 4. category — input

> panel type category

- `identifier`: `"category"`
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

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `c730235bb8f79a3d673e2e847133ce65c1ce48e89696acdf20320e3d4e9bf792`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_ui.cc:1683](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_ui.cc#L1683) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_ui.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
