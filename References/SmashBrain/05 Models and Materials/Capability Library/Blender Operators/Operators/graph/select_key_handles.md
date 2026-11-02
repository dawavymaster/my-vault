---
title: "bpy.ops.graph.select_key_handles"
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

# bpy.ops.graph.select_key_handles

Related: [graph namespace](../../Namespaces/graph.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

For selected keyframes, select/deselect any combination of the key itself and its handles

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GRAPH_OT_select_key_handles` |
| Display name | Select Key / Handles |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `left_handle_action` — ENUM

Effect on the left handle

| Metadata | Value |
| --- | --- |
| `name` | "Left Handle" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SELECT" |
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
| `SELECT` | Select | 0 |  |
| `DESELECT` | Deselect | 1 |  |
| `KEEP` | Keep | 2 | Leave as is |

### `right_handle_action` — ENUM

Effect on the right handle

| Metadata | Value |
| --- | --- |
| `name` | "Right Handle" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SELECT" |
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
| `SELECT` | Select | 0 |  |
| `DESELECT` | Deselect | 1 |  |
| `KEEP` | Keep | 2 | Leave as is |

### `key_action` — ENUM

Effect on the key itself

| Metadata | Value |
| --- | --- |
| `name` | "Key" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "KEEP" |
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
| `SELECT` | Select | 0 |  |
| `DESELECT` | Deselect | 1 |  |
| `KEEP` | Keep | 2 | Leave as is |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.graph.html#bpy.ops.graph.select_key_handles). Individual endpoint not verified.
