---
title: "bpy.ops.screen.space_type_set_or_cycle"
date: 2026-10-17
tags: [blender-operators, official-reference, imported-metadata]
evidence: imported-unreviewed
implementation: false
tested_operator_call: false
tested_poll: false
blender_version: "4.4.3"
build_hash: "802179c51ccc"
license: "GPL-3.0-or-later; upstream notices retained"
---

# bpy.ops.screen.space_type_set_or_cycle

Related: [screen namespace](../../Namespaces/screen.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Set the space type or cycle subtype

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCREEN_OT_space_type_set_or_cycle` |
| Display name | Cycle Space Type Set |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `space_type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "EMPTY" |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": true,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `EMPTY` | Empty | 0 |  |
| `VIEW_3D` | 3D Viewport | 1 | Manipulate objects in a 3D environment |
| `IMAGE_EDITOR` | UV/Image Editor | 6 | View and edit images and UV Maps |
| `NODE_EDITOR` | Node Editor | 16 | Editor for node-based shading and compositing tools |
| `SEQUENCE_EDITOR` | Video Sequencer | 8 | Video editing tools |
| `CLIP_EDITOR` | Movie Clip Editor | 20 | Motion tracking tools |
| `DOPESHEET_EDITOR` | Dope Sheet | 12 | Adjust timing of keyframes |
| `GRAPH_EDITOR` | Graph Editor | 2 | Edit drivers and keyframe interpolation |
| `NLA_EDITOR` | Nonlinear Animation | 13 | Combine and layer Actions |
| `TEXT_EDITOR` | Text Editor | 9 | Edit scripts and in-file documentation |
| `CONSOLE` | Python Console | 18 | Interactive programmatic console for advanced editing and script development |
| `INFO` | Info | 7 | Log of operations, warnings and error messages |
| `TOPBAR` | Top Bar | 21 | Global bar at the top of the screen for global per-window settings |
| `STATUSBAR` | Status Bar | 22 | Global bar at the bottom of the screen for general status information |
| `OUTLINER` | Outliner | 3 | Overview of scene graph and all available data-blocks |
| `PROPERTIES` | Properties | 4 | Edit properties of active object and related data-blocks |
| `FILE_BROWSER` | File Browser | 5 | Browse for files and assets |
| `SPREADSHEET` | Spreadsheet | 23 | Explore geometry data in a table |
| `PREFERENCES` | Preferences | 19 | Edit persistent configuration settings |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.screen.html#bpy.ops.screen.space_type_set_or_cycle). Individual endpoint not verified.
