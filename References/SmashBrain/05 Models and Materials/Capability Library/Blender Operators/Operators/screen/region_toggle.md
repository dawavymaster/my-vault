---
title: "bpy.ops.screen.region_toggle"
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

# bpy.ops.screen.region_toggle

Related: [screen namespace](../../Namespaces/screen.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Hide or unhide the region

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCREEN_OT_region_toggle` |
| Display name | Toggle Region |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `region_type` — ENUM

Type of the region to toggle

| Metadata | Value |
| --- | --- |
| `name` | "Region Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "WINDOW" |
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
| `WINDOW` | Window | 0 |  |
| `HEADER` | Header | 1 |  |
| `CHANNELS` | Channels | 2 |  |
| `TEMPORARY` | Temporary | 3 |  |
| `UI` | Sidebar | 4 |  |
| `TOOLS` | Tools | 5 |  |
| `TOOL_PROPS` | Tool Properties | 6 |  |
| `ASSET_SHELF` | Asset Shelf | 14 |  |
| `ASSET_SHELF_HEADER` | Asset Shelf Header | 15 |  |
| `PREVIEW` | Preview | 7 |  |
| `HUD` | Floating Region | 8 |  |
| `NAVIGATION_BAR` | Navigation Bar | 9 |  |
| `EXECUTE` | Execute Buttons | 10 |  |
| `FOOTER` | Footer | 11 |  |
| `TOOL_HEADER` | Tool Header | 12 |  |
| `XR` | XR | 13 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.screen.html#bpy.ops.screen.region_toggle). Individual endpoint not verified.
