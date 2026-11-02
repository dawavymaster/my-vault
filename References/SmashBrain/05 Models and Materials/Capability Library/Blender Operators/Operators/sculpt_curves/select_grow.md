---
title: "bpy.ops.sculpt_curves.select_grow"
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

# bpy.ops.sculpt_curves.select_grow

Related: [sculpt_curves namespace](../../Namespaces/sculpt_curves.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Select curves which are close to curves that are selected already

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCULPT_CURVES_OT_select_grow` |
| Display name | Select Grow |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `distance` — FLOAT

By how much to grow the selection

| Metadata | Value |
| --- | --- |
| `name` | "Distance" |
| `subtype` | "DISTANCE" |
| `unit` | "LENGTH" |
| `default` | 0.10000000149011612 |
| `hard_min` | -3.4028234663852886e+38 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | -10.0 |
| `soft_max` | 10.0 |
| `step` | 1.0 |
| `precision` | 3 |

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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.sculpt_curves.html#bpy.ops.sculpt_curves.select_grow). Individual endpoint not verified.
