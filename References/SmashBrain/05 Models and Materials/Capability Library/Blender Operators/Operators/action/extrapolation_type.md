---
title: "bpy.ops.action.extrapolation_type"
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

# bpy.ops.action.extrapolation_type

Related: [action namespace](../../Namespaces/action.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Set extrapolation mode for selected F-Curves

| Identity | Captured value |
| --- | --- |
| RNA identifier | `ACTION_OT_extrapolation_type` |
| Display name | Set F-Curve Extrapolation |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "CONSTANT" |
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
| `CONSTANT` | Constant Extrapolation | 0 | Values on endpoint keyframes are held |
| `LINEAR` | Linear Extrapolation | 1 | Straight-line slope of end segments are extended past the endpoint keyframes |
| `MAKE_CYCLIC` | Make Cyclic (F-Modifier) | -1 | Add Cycles F-Modifier if one doesn't exist already |
| `CLEAR_CYCLIC` | Clear Cyclic (F-Modifier) | -2 | Remove Cycles F-Modifier if not needed anymore |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.action.html#bpy.ops.action.extrapolation_type). Individual endpoint not verified.
