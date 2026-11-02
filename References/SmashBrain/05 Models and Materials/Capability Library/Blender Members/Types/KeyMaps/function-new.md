---
title: "bpy.types.KeyMaps.new (function)"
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
symbol_key: "KeyMaps:function:new"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "7e3062e2deeed0454a8e8b306752d4db685573f657c1b10bf348c9549b617e71"
source_json_path: "types.KeyMaps.own_functions[0]"
---

# bpy.types.KeyMaps.new (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMaps.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> Ensure the keymap exists. This will return the one with the given name/space type/region type, or create a new one if it does not exist yet.

## Function metadata

- `identifier`: `"new"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. name — input

- `identifier`: `"name"`
- `name`: `"Name"`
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

### 2. space\_type — input

- `identifier`: `"space_type"`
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

### 3. region\_type — input

- `identifier`: `"region_type"`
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

### 4. modal — input

> Keymap for modal operators

- `identifier`: `"modal"`
- `name`: `"Modal"`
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

### 5. tool — input

> Keymap for active tools

- `identifier`: `"tool"`
- `name`: `"Tool"`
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

### 6. keymap — output

> Added key map

- `identifier`: `"keymap"`
- `name`: `"Key Map"`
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

## Recorded type relationships

- [keymap.fixed\_type → KeyMap](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMap.md) · [documented own members](../KeyMap/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `7e3062e2deeed0454a8e8b306752d4db685573f657c1b10bf348c9549b617e71`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm.cc:2749](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2749) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
