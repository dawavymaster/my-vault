---
title: "bpy.ops.grease_pencil.insert_blank_frame"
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

# bpy.ops.grease_pencil.insert_blank_frame

Related: [grease_pencil namespace](../../Namespaces/grease_pencil.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Insert a blank frame on the current scene frame

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GREASE_PENCIL_OT_insert_blank_frame` |
| Display name | Insert Blank Frame |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `all_layers` — BOOLEAN

Insert a blank frame in all editable layers

| Metadata | Value |
| --- | --- |
| `name` | "All Layers" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | false |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": true,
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

### `duration` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Duration" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0 |
| `hard_min` | 0 |
| `hard_max` | 1048574 |
| `soft_min` | 0 |
| `soft_max` | 100 |
| `step` | 1 |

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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.grease_pencil.html#bpy.ops.grease_pencil.insert_blank_frame). Individual endpoint not verified.
