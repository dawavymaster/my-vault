---
title: "bpy.ops.wm.tool_set_by_brush_type"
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

# bpy.ops.wm.tool_set_by_brush_type

Related: [wm namespace](../../Namespaces/wm.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Look up the most appropriate tool for the given brush type and activate that

| Identity | Captured value |
| --- | --- |
| RNA identifier | `WM_OT_tool_set_by_brush_type` |
| Display name | Set Tool by Brush Type |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `brush_type` — STRING

Brush type identifier for which the most appropriate tool will be looked up

| Metadata | Value |
| --- | --- |
| `name` | "Brush Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "" |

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
  "is_never_none": true,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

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
| `VIEW_3D` | 3D Viewport | 1 |  |
| `IMAGE_EDITOR` | UV/Image Editor | 6 |  |
| `NODE_EDITOR` | Node Editor | 16 |  |
| `SEQUENCE_EDITOR` | Video Sequencer | 8 |  |
| `CLIP_EDITOR` | Movie Clip Editor | 20 |  |
| `DOPESHEET_EDITOR` | Dope Sheet | 12 |  |
| `GRAPH_EDITOR` | Graph Editor | 2 |  |
| `NLA_EDITOR` | Nonlinear Animation | 13 |  |
| `TEXT_EDITOR` | Text Editor | 9 |  |
| `CONSOLE` | Python Console | 18 |  |
| `INFO` | Info | 7 |  |
| `TOPBAR` | Top Bar | 21 |  |
| `STATUSBAR` | Status Bar | 22 |  |
| `OUTLINER` | Outliner | 3 |  |
| `PROPERTIES` | Properties | 4 |  |
| `FILE_BROWSER` | File Browser | 5 |  |
| `SPREADSHEET` | Spreadsheet | 23 |  |
| `PREFERENCES` | Preferences | 19 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.wm.html#bpy.ops.wm.tool_set_by_brush_type). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/wm.py](../../Sources/scripts/startup/bl_operators/wm.py), class `WM_OT_tool_set_by_brush_type`, line 2416; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
