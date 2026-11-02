---
title: "bpy.ops.constraint.followpath_path_animate"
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

# bpy.ops.constraint.followpath_path_animate

Related: [constraint namespace](../../Namespaces/constraint.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add default animation for path used by constraint if it isn't animated already

| Identity | Captured value |
| --- | --- |
| RNA identifier | `CONSTRAINT_OT_followpath_path_animate` |
| Display name | Auto Animate Path |
| RNA base | `OperatorProperties` |
| Keyword-property records | 4 |

## Parameters

### `constraint` — STRING

Name of the constraint to edit

| Metadata | Value |
| --- | --- |
| `name` | "Constraint" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "" |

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
  "is_never_none": true,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

### `owner` — ENUM

The owner of this constraint

| Metadata | Value |
| --- | --- |
| `name` | "Owner" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "OBJECT" |
| `default_validation` | "matches-static-enum-identifiers" |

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
  "is_animatable": true,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `OBJECT` | Object | 0 | Edit a constraint on the active object |
| `BONE` | Bone | 1 | Edit a constraint on the active bone |

### `frame_start` — INT

First frame of path animation

| Metadata | Value |
| --- | --- |
| `name` | "Start Frame" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | -1048574 |
| `hard_max` | 1048574 |
| `soft_min` | -1048574 |
| `soft_max` | 1048574 |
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

### `length` — INT

Number of frames that path animation should take

| Metadata | Value |
| --- | --- |
| `name` | "Length" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 100 |
| `hard_min` | 0 |
| `hard_max` | 1048574 |
| `soft_min` | 0 |
| `soft_max` | 1048574 |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.constraint.html#bpy.ops.constraint.followpath_path_animate). Individual endpoint not verified.
