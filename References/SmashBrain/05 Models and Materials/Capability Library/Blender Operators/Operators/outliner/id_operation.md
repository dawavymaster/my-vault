---
title: "bpy.ops.outliner.id_operation"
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

# bpy.ops.outliner.id_operation

Related: [outliner namespace](../../Namespaces/outliner.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

General data-block management operations

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OUTLINER_OT_id_operation` |
| Display name | Outliner ID Data Operation |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "ID Data Operation" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "UNLINK" |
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
| `UNLINK` | Unlink | 1 |  |
| `LOCAL` | Make Local | 2 |  |
| `SINGLE` | Make Single User | 3 |  |
| `DELETE` | Delete | 4 |  |
| `REMAP` | Remap Users | 5 | Make all users of selected data-blocks to use instead current (clicked) one |
| `COPY` | Copy | 6 |  |
| `PASTE` | Paste | 7 |  |
| `ADD_FAKE` | Add Fake User | 8 | Ensure data-block gets saved even if it isn't in use (e.g. for motion and material libraries) |
| `CLEAR_FAKE` | Clear Fake User | 9 |  |
| `RENAME` | Rename | 10 |  |
| `SELECT_LINKED` | Select Linked | 11 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.outliner.html#bpy.ops.outliner.id_operation). Individual endpoint not verified.
