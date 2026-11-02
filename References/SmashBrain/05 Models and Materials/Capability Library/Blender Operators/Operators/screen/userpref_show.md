---
title: "bpy.ops.screen.userpref_show"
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

# bpy.ops.screen.userpref_show

Related: [screen namespace](../../Namespaces/screen.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Edit user preferences and system settings

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCREEN_OT_userpref_show` |
| Display name | Open Preferences... |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `section` — ENUM

Section to activate in the Preferences

| Metadata | Value |
| --- | --- |
| `name` | "" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "INTERFACE" |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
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
| `INTERFACE` | Interface | 0 |  |
| `VIEWPORT` | Viewport | 12 |  |
| `LIGHTS` | Lights | 7 |  |
| `EDITING` | Editing | 1 |  |
| `ANIMATION` | Animation | 13 |  |
| `EXTENSIONS` | Get Extensions | 17 | Browse, install and manage extensions from remote and local repositories |
| `ADDONS` | Add-ons | 6 | Manage add-ons installed via Extensions |
| `THEMES` | Themes | 4 | Edit and save themes installed via Extensions |
| `INPUT` | Input | 5 |  |
| `NAVIGATION` | Navigation | 14 |  |
| `KEYMAP` | Keymap | 8 |  |
| `SYSTEM` | System | 3 |  |
| `SAVE_LOAD` | Save & Load | 2 |  |
| `FILE_PATHS` | File Paths | 15 |  |
| `EXPERIMENTAL` | Experimental | 16 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.screen.html#bpy.ops.screen.userpref_show). Individual endpoint not verified.
