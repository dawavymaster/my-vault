---
title: "bpy.ops.pose.selection_set_select"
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

# bpy.ops.pose.selection_set_select

Related: [pose namespace](../../Namespaces/pose.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Select the bones from this Selection Set

| Identity | Captured value |
| --- | --- |
| RNA identifier | `POSE_OT_selection_set_select` |
| Display name | Select Selection Set |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `selection_set_index` — INT

Which Selection Set to select; -1 uses the active Selection Set

| Metadata | Value |
| --- | --- |
| `name` | "Selection Set Index" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | -1 |
| `hard_min` | -2147483648 |
| `hard_max` | 2147483647 |
| `soft_min` | -2147483648 |
| `soft_max` | 2147483647 |
| `step` | 1 |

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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.pose.html#bpy.ops.pose.selection_set_select). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/bone_selection_sets.py](../../Sources/scripts/startup/bl_operators/bone_selection_sets.py), class `POSE_OT_selection_set_select`, line 222; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
