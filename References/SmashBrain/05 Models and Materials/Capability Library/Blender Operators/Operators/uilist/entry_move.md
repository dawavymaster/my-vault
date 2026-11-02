---
title: "bpy.ops.uilist.entry_move"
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

# bpy.ops.uilist.entry_move

Related: [uilist namespace](../../Namespaces/uilist.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Move an entry in the list up or down

| Identity | Captured value |
| --- | --- |
| RNA identifier | `UILIST_OT_entry_move` |
| Display name | Move Entry |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `list_path` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "list_path" |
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

### `active_index_path` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "active_index_path" |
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

### `direction` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Direction" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "UP" |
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
| `UP` | UP | 0 | UP |
| `DOWN` | DOWN | 1 | DOWN |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.uilist.html#bpy.ops.uilist.entry_move). Individual endpoint not verified.
- Installed declaration [startup/bl_ui/generic_ui_list.py](../../Sources/scripts/startup/bl_ui/generic_ui_list.py), class `UILIST_OT_entry_move`, line 223; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
