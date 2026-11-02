---
title: "bpy.types.KeyMaps"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.KeyMaps.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.KeyMaps

[Archive index](../INDEX.md) · [Subject route](../Subjects/Interface%20Editors%20and%20Input.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [KeyMaps](https://docs.blender.org/api/4.4/bpy.types.KeyMaps.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `KeyMaps`
- Python name exposed in `bpy.types`: `KeyMaps`
- RNA display name: Key Maps

Collection of keymaps

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_wm.cc:2749](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2749) · [preserved source](../Sources/source/blender/makesrna/intern/rna_wm.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.
No additional properties are defined at this RNA level. See inherited members below.

## Functions defined at this RNA level


### function new

Ensure the keymap exists. This will return the one with the given name/space type/region type, or create a new one if it does not exist yet.

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter name

_No description is exposed for this field in this RNA snapshot._

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter space_type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"EMPTY"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `EMPTY` | Empty |  | 0 |
| `VIEW_3D` | 3D Viewport | Manipulate objects in a 3D environment | 1 |
| `IMAGE_EDITOR` | UV/Image Editor | View and edit images and UV Maps | 6 |
| `NODE_EDITOR` | Node Editor | Editor for node-based shading and compositing tools | 16 |
| `SEQUENCE_EDITOR` | Video Sequencer | Video editing tools | 8 |
| `CLIP_EDITOR` | Movie Clip Editor | Motion tracking tools | 20 |
| `DOPESHEET_EDITOR` | Dope Sheet | Adjust timing of keyframes | 12 |
| `GRAPH_EDITOR` | Graph Editor | Edit drivers and keyframe interpolation | 2 |
| `NLA_EDITOR` | Nonlinear Animation | Combine and layer Actions | 13 |
| `TEXT_EDITOR` | Text Editor | Edit scripts and in-file documentation | 9 |
| `CONSOLE` | Python Console | Interactive programmatic console for advanced editing and script development | 18 |
| `INFO` | Info | Log of operations, warnings and error messages | 7 |
| `TOPBAR` | Top Bar | Global bar at the top of the screen for global per-window settings | 21 |
| `STATUSBAR` | Status Bar | Global bar at the bottom of the screen for general status information | 22 |
| `OUTLINER` | Outliner | Overview of scene graph and all available data-blocks | 3 |
| `PROPERTIES` | Properties | Edit properties of active object and related data-blocks | 4 |
| `FILE_BROWSER` | File Browser | Browse for files and assets | 5 |
| `SPREADSHEET` | Spreadsheet | Explore geometry data in a table | 23 |
| `PREFERENCES` | Preferences | Edit persistent configuration settings | 19 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter region_type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"WINDOW"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `WINDOW` | Window |  | 0 |
| `HEADER` | Header |  | 1 |
| `CHANNELS` | Channels |  | 2 |
| `TEMPORARY` | Temporary |  | 3 |
| `UI` | Sidebar |  | 4 |
| `TOOLS` | Tools |  | 5 |
| `TOOL_PROPS` | Tool Properties |  | 6 |
| `ASSET_SHELF` | Asset Shelf |  | 14 |
| `ASSET_SHELF_HEADER` | Asset Shelf Header |  | 15 |
| `PREVIEW` | Preview |  | 7 |
| `HUD` | Floating Region |  | 8 |
| `NAVIGATION_BAR` | Navigation Bar |  | 9 |
| `EXECUTE` | Execute Buttons |  | 10 |
| `FOOTER` | Footer |  | 11 |
| `TOOL_HEADER` | Tool Header |  | 12 |
| `XR` | XR |  | 13 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter modal

Keymap for modal operators

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

#### parameter tool

Keymap for active tools

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

#### parameter keymap

Added key map

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMap](KeyMap.md)

### function remove

remove

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter keymap

Removed key map

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMap](KeyMap.md)

### function clear

Remove all keymaps.

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

No parameters are exposed by RNA.

### function find

find

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter name

_No description is exposed for this field in this RNA snapshot._

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter space_type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"EMPTY"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `EMPTY` | Empty |  | 0 |
| `VIEW_3D` | 3D Viewport | Manipulate objects in a 3D environment | 1 |
| `IMAGE_EDITOR` | UV/Image Editor | View and edit images and UV Maps | 6 |
| `NODE_EDITOR` | Node Editor | Editor for node-based shading and compositing tools | 16 |
| `SEQUENCE_EDITOR` | Video Sequencer | Video editing tools | 8 |
| `CLIP_EDITOR` | Movie Clip Editor | Motion tracking tools | 20 |
| `DOPESHEET_EDITOR` | Dope Sheet | Adjust timing of keyframes | 12 |
| `GRAPH_EDITOR` | Graph Editor | Edit drivers and keyframe interpolation | 2 |
| `NLA_EDITOR` | Nonlinear Animation | Combine and layer Actions | 13 |
| `TEXT_EDITOR` | Text Editor | Edit scripts and in-file documentation | 9 |
| `CONSOLE` | Python Console | Interactive programmatic console for advanced editing and script development | 18 |
| `INFO` | Info | Log of operations, warnings and error messages | 7 |
| `TOPBAR` | Top Bar | Global bar at the top of the screen for global per-window settings | 21 |
| `STATUSBAR` | Status Bar | Global bar at the bottom of the screen for general status information | 22 |
| `OUTLINER` | Outliner | Overview of scene graph and all available data-blocks | 3 |
| `PROPERTIES` | Properties | Edit properties of active object and related data-blocks | 4 |
| `FILE_BROWSER` | File Browser | Browse for files and assets | 5 |
| `SPREADSHEET` | Spreadsheet | Explore geometry data in a table | 23 |
| `PREFERENCES` | Preferences | Edit persistent configuration settings | 19 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter region_type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"WINDOW"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `WINDOW` | Window |  | 0 |
| `HEADER` | Header |  | 1 |
| `CHANNELS` | Channels |  | 2 |
| `TEMPORARY` | Temporary |  | 3 |
| `UI` | Sidebar |  | 4 |
| `TOOLS` | Tools |  | 5 |
| `TOOL_PROPS` | Tool Properties |  | 6 |
| `ASSET_SHELF` | Asset Shelf |  | 14 |
| `ASSET_SHELF_HEADER` | Asset Shelf Header |  | 15 |
| `PREVIEW` | Preview |  | 7 |
| `HUD` | Floating Region |  | 8 |
| `NAVIGATION_BAR` | Navigation Bar |  | 9 |
| `EXECUTE` | Execute Buttons |  | 10 |
| `FOOTER` | Footer |  | 11 |
| `TOOL_HEADER` | Tool Header |  | 12 |
| `XR` | XR |  | 13 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter keymap

Corresponding key map

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMap](KeyMap.md)

### function find_modal

find_modal

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter name

_No description is exposed for this field in this RNA snapshot._

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter keymap

Corresponding key map

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMap](KeyMap.md)

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [KeyConfig](KeyConfig.md) — property container/interface `keymaps`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of KeyMaps](../../../Capability%20Library/Blender%20Members/Types/KeyMaps/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
