---
title: "bpy.ops.wm.batch_rename"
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

# bpy.ops.wm.batch_rename

Related: [wm namespace](../../Namespaces/wm.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Rename multiple items at once

| Identity | Captured value |
| --- | --- |
| RNA identifier | `WM_OT_batch_rename` |
| Display name | Batch Rename |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `data_type` — ENUM

Type of data to rename

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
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
| `OBJECT` | Objects | 0 |  |
| `COLLECTION` | Collections | 1 |  |
| `MATERIAL` | Materials | 2 |  |
| `MESH` | Meshes | 3 |  |
| `CURVE` | Curves | 4 |  |
| `META` | Metaballs | 5 |  |
| `VOLUME` | Volumes | 6 |  |
| `GPENCIL` | Grease Pencils | 7 |  |
| `ARMATURE` | Armatures | 8 |  |
| `LATTICE` | Lattices | 9 |  |
| `LIGHT` | Lights | 10 |  |
| `LIGHT_PROBE` | Light Probes | 11 |  |
| `CAMERA` | Cameras | 12 |  |
| `SPEAKER` | Speakers | 13 |  |
| `BONE` | Bones | 14 |  |
| `NODE` | Nodes | 15 |  |
| `SEQUENCE_STRIP` | Sequence Strips | 16 |  |
| `ACTION_CLIP` | Action Clips | 17 |  |
| `SCENE` | Scenes | 18 |  |
| `BRUSH` | Brushes | 19 |  |

### `data_source` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Source" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SELECT" |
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
| `SELECT` | Selected | 0 |  |
| `ALL` | All | 1 |  |

### `actions` — COLLECTION

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "actions" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "BatchRenameAction" |

Property flags (not operator registration options):

```json
{
  "is_readonly": true,
  "is_required": false,
  "is_enum_flag": false,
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.wm.html#bpy.ops.wm.batch_rename). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/wm.py](../../Sources/scripts/startup/bl_operators/wm.py), class `WM_OT_batch_rename`, line 2743; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
