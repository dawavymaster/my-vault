---
title: "bpy.ops.object.vertex_group_lock"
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

# bpy.ops.object.vertex_group_lock

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Change the lock state of all or some vertex groups of active object

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_vertex_group_lock` |
| Display name | Change the Lock On Vertex Groups |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `action` — ENUM

Lock action to execute on vertex groups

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
| `TOGGLE` | Toggle | 0 | Unlock all vertex groups if there is at least one locked group, lock all in other case |
| `LOCK` | Lock | 1 | Lock all vertex groups |
| `UNLOCK` | Unlock | 2 | Unlock all vertex groups |
| `INVERT` | Invert | 3 | Invert the lock state of all vertex groups |

### `mask` — ENUM

Apply the action based on vertex group selection

| Metadata | Value |
| --- | --- |
| `name` | "Mask" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ALL" |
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
| `ALL` | All | 0 | Apply action to all vertex groups |
| `SELECTED` | Selected | 1 | Apply to selected vertex groups |
| `UNSELECTED` | Unselected | 2 | Apply to unselected vertex groups |
| `INVERT_UNSELECTED` | Invert Unselected | 3 | Apply the opposite of Lock/Unlock to unselected vertex groups |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.vertex_group_lock). Individual endpoint not verified.
