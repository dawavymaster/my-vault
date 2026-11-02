---
title: "bpy.ops.rigidbody.connect"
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

# bpy.ops.rigidbody.connect

Related: [rigidbody namespace](../../Namespaces/rigidbody.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Create rigid body constraints between selected rigid bodies

| Identity | Captured value |
| --- | --- |
| RNA identifier | `RIGIDBODY_OT_connect` |
| Display name | Connect Rigid Bodies |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `con_type` — ENUM

Type of generated constraint

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "FIXED" |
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
| `FIXED` | Fixed | 8 | Glue rigid bodies together |
| `POINT` | Point | 0 | Constrain rigid bodies to move around common pivot point |
| `HINGE` | Hinge | 1 | Restrict rigid body rotation to one axis |
| `SLIDER` | Slider | 3 | Restrict rigid body translation to one axis |
| `PISTON` | Piston | 9 | Restrict rigid body translation and rotation to one axis |
| `GENERIC` | Generic | 5 | Restrict translation and rotation to specified axes |
| `GENERIC_SPRING` | Generic Spring | 6 | Restrict translation and rotation to specified axes with springs |
| `MOTOR` | Motor | 11 | Drive rigid body around or along an axis |

### `pivot_type` — ENUM

Constraint pivot location

| Metadata | Value |
| --- | --- |
| `name` | "Location" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "CENTER" |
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
| `CENTER` | Center | 0 | Pivot location is between the constrained rigid bodies |
| `ACTIVE` | Active | 1 | Pivot location is at the active object position |
| `SELECTED` | Selected | 2 | Pivot location is at the selected object position |

### `connection_pattern` — ENUM

Pattern used to connect objects

| Metadata | Value |
| --- | --- |
| `name` | "Connection Pattern" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SELECTED_TO_ACTIVE" |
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
| `SELECTED_TO_ACTIVE` | Selected to Active | 0 | Connect selected objects to the active object |
| `CHAIN_DISTANCE` | Chain by Distance | 1 | Connect objects as a chain based on distance, starting at the active object |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.rigidbody.html#bpy.ops.rigidbody.connect). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/rigidbody.py](../../Sources/scripts/startup/bl_operators/rigidbody.py), class `ConnectRigidBodies`, line 202; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
