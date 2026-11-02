---
title: "bpy.ops.nla.bake"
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

# bpy.ops.nla.bake

Related: [nla namespace](../../Namespaces/nla.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Bake all selected objects location/scale/rotation animation to an action

| Identity | Captured value |
| --- | --- |
| RNA identifier | `NLA_OT_bake` |
| Display name | Bake Action |
| RNA base | `OperatorProperties` |
| Keyword-property records | 11 |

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

Number of frames to skip forward while baking each frame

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

### `only_selected` — BOOLEAN

Only key selected bones (Pose baking only)

| Metadata | Value |
| --- | --- |
| `name` | "Only Selected Bones" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | true |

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

### `visual_keying` — BOOLEAN

Keyframe from the final transformations (with constraints applied)

| Metadata | Value |
| --- | --- |
| `name` | "Visual Keying" |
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

### `clear_constraints` — BOOLEAN

Remove all constraints from keyed object/bones. To get a correct bake with this setting Visual Keying should be enabled

| Metadata | Value |
| --- | --- |
| `name` | "Clear Constraints" |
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

### `clear_parents` — BOOLEAN

Bake animation onto the object then clear parents (objects only)

| Metadata | Value |
| --- | --- |
| `name` | "Clear Parents" |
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

### `use_current_action` — BOOLEAN

Bake animation into current action, instead of creating a new one (useful for baking only part of bones in an armature)

| Metadata | Value |
| --- | --- |
| `name` | "Overwrite Current Action" |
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

### `clean_curves` — BOOLEAN

After baking curves, remove redundant keys

| Metadata | Value |
| --- | --- |
| `name` | "Clean Curves" |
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

### `bake_types` — ENUM

Which data's transformations to bake

| Metadata | Value |
| --- | --- |
| `name` | "Bake Data" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_flag` | ["POSE"] |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": true,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `POSE` | Pose | 1 | Bake bones transformations |
| `OBJECT` | Object | 2 | Bake object transformations |

### `channel_types` — ENUM

Which channels to bake

| Metadata | Value |
| --- | --- |
| `name` | "Channels" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_flag` | ["BBONE", "LOCATION", "PROPS", "ROTATION", "SCALE"] |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": true,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `LOCATION` | Location | 1 | Bake location channels |
| `ROTATION` | Rotation | 2 | Bake rotation channels |
| `SCALE` | Scale | 4 | Bake scale channels |
| `BBONE` | B-Bone | 8 | Bake B-Bone channels |
| `PROPS` | Custom Properties | 16 | Bake custom properties |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.nla.html#bpy.ops.nla.bake). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/anim.py](../../Sources/scripts/startup/bl_operators/anim.py), class `NLA_OT_bake`, line 190; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
