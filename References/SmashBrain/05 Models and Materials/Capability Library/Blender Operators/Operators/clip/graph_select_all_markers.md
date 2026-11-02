---
title: "bpy.ops.clip.graph_select_all_markers"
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

# bpy.ops.clip.graph_select_all_markers

Related: [clip namespace](../../Namespaces/clip.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Change selection of all markers of active track

| Identity | Captured value |
| --- | --- |
| RNA identifier | `CLIP_OT_graph_select_all_markers` |
| Display name | (De)select All Markers |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `action` — ENUM

Selection action to execute

| Metadata | Value |
| --- | --- |
| `name` | "Action" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "TOGGLE" |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
  "is_skip_save": true,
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
| `TOGGLE` | Toggle | 0 | Toggle selection for all elements |
| `SELECT` | Select | 1 | Select all elements |
| `DESELECT` | Deselect | 2 | Deselect all elements |
| `INVERT` | Invert | 3 | Invert selection of all elements |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.clip.html#bpy.ops.clip.graph_select_all_markers). Individual endpoint not verified.
