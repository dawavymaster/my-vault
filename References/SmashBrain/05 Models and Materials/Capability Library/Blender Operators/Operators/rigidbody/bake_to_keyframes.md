---
title: "bpy.ops.rigidbody.bake_to_keyframes"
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

# bpy.ops.rigidbody.bake_to_keyframes

Related: [rigidbody namespace](../../Namespaces/rigidbody.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Bake rigid body transformations of selected objects to keyframes

| Identity | Captured value |
| --- | --- |
| RNA identifier | `RIGIDBODY_OT_bake_to_keyframes` |
| Display name | Bake to Keyframes |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `frame_start` — INT

Start frame for baking

| Metadata | Value |
| --- | --- |
| `name` | "Start Frame" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 0 |
| `hard_max` | 300000 |
| `soft_min` | 0 |
| `soft_max` | 300000 |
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

### `frame_end` — INT

End frame for baking

| Metadata | Value |
| --- | --- |
| `name` | "End Frame" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 250 |
| `hard_min` | 1 |
| `hard_max` | 300000 |
| `soft_min` | 1 |
| `soft_max` | 300000 |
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

### `step` — INT

Frame Step

| Metadata | Value |
| --- | --- |
| `name` | "Frame Step" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 1 |
| `hard_max` | 120 |
| `soft_min` | 1 |
| `soft_max` | 120 |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.rigidbody.html#bpy.ops.rigidbody.bake_to_keyframes). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/rigidbody.py](../../Sources/scripts/startup/bl_operators/rigidbody.py), class `BakeToKeyframes`, line 78; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
