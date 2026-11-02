---
title: "bpy.ops.preferences.theme_install"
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

# bpy.ops.preferences.theme_install

Related: [preferences namespace](../../Namespaces/preferences.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Load and apply a Blender XML theme file

| Identity | Captured value |
| --- | --- |
| RNA identifier | `PREFERENCES_OT_theme_install` |
| Display name | Install Theme... |
| RNA base | `OperatorProperties` |
| Keyword-property records | 4 |

## Parameters

### `overwrite` — BOOLEAN

Remove existing theme file if exists

| Metadata | Value |
| --- | --- |
| `name` | "Overwrite" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | true |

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
  "is_overridable": false,
  "is_array": false
}
```

### `filepath` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "filepath" |
| `subtype` | "FILE_PATH" |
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

### `filter_folder` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Filter folders" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | true |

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
  "is_animatable": false,
  "is_overridable": false,
  "is_array": false
}
```

### `filter_glob` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "filter_glob" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "*.xml" |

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
  "is_never_none": true,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.preferences.html#bpy.ops.preferences.theme_install). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/userpref.py](../../Sources/scripts/startup/bl_operators/userpref.py), class `PREFERENCES_OT_theme_install`, line 558; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
