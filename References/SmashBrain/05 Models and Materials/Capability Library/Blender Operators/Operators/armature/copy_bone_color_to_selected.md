---
title: "bpy.ops.armature.copy_bone_color_to_selected"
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

# bpy.ops.armature.copy_bone_color_to_selected

Related: [armature namespace](../../Namespaces/armature.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Copy the bone color of the active bone to all selected bones

| Identity | Captured value |
| --- | --- |
| RNA identifier | `ARMATURE_OT_copy_bone_color_to_selected` |
| Display name | Copy Colors to Selected |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `bone_type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "EDIT" |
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
| `EDIT` | Bone | 0 | Copy Bone colors from the active bone to all selected bones |
| `POSE` | Pose Bone | 1 | Copy Pose Bone colors from the active pose bone to all selected pose bones |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.armature.html#bpy.ops.armature.copy_bone_color_to_selected). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/anim.py](../../Sources/scripts/startup/bl_operators/anim.py), class `ARMATURE_OT_copy_bone_color_to_selected`, line 457; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
