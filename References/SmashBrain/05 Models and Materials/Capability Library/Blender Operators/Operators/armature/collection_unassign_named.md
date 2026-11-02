---
title: "bpy.ops.armature.collection_unassign_named"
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

# bpy.ops.armature.collection_unassign_named

Related: [armature namespace](../../Namespaces/armature.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Unassign the named bone from this bone collection

| Identity | Captured value |
| --- | --- |
| RNA identifier | `ARMATURE_OT_collection_unassign_named` |
| Display name | Remove Bone from Bone Collection |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `name` — STRING

Name of the bone collection to unassign this bone from; empty to unassign from the active bone collection

| Metadata | Value |
| --- | --- |
| `name` | "Bone Collection" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "" |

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
  "is_never_none": true,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

### `bone_name` — STRING

Name of the bone to unassign from the collection; empty to use the active bone

| Metadata | Value |
| --- | --- |
| `name` | "Bone Name" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "" |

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
  "is_never_none": true,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.armature.html#bpy.ops.armature.collection_unassign_named). Individual endpoint not verified.
