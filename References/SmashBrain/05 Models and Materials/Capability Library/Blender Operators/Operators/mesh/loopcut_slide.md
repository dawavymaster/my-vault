---
title: "bpy.ops.mesh.loopcut_slide"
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

# bpy.ops.mesh.loopcut_slide

Related: [mesh namespace](../../Namespaces/mesh.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Cut mesh loop and slide it

| Identity | Captured value |
| --- | --- |
| RNA identifier | `MESH_OT_loopcut_slide` |
| Display name | Loop Cut and Slide |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `MESH_OT_loopcut` — POINTER

Add a new loop between existing loops

| Metadata | Value |
| --- | --- |
| `name` | "Loop Cut" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "MESH_OT_loopcut" |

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

### `TRANSFORM_OT_edge_slide` — POINTER

Slide an edge loop along a mesh

| Metadata | Value |
| --- | --- |
| `name` | "Edge Slide" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "TRANSFORM_OT_edge_slide" |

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

## Typed relationships

- [`MESH_OT_loopcut` → bpy.ops.mesh.loopcut](loopcut.md) (RNA typed property; macro/operation execution not tested).
- [`TRANSFORM_OT_edge_slide` → bpy.ops.transform.edge_slide](../transform/edge_slide.md) (RNA typed property; macro/operation execution not tested).

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.mesh.html#bpy.ops.mesh.loopcut_slide). Individual endpoint not verified.
