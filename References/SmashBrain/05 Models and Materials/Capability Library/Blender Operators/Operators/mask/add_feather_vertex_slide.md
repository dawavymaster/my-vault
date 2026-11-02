---
title: "bpy.ops.mask.add_feather_vertex_slide"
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

# bpy.ops.mask.add_feather_vertex_slide

Related: [mask namespace](../../Namespaces/mask.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add new vertex to feather and slide it

| Identity | Captured value |
| --- | --- |
| RNA identifier | `MASK_OT_add_feather_vertex_slide` |
| Display name | Add Feather Vertex and Slide |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `MASK_OT_add_feather_vertex` — POINTER

Add vertex to feather

| Metadata | Value |
| --- | --- |
| `name` | "Add Feather Vertex" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "MASK_OT_add_feather_vertex" |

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

### `MASK_OT_slide_point` — POINTER

Slide control points

| Metadata | Value |
| --- | --- |
| `name` | "Slide Point" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "MASK_OT_slide_point" |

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

- [`MASK_OT_add_feather_vertex` → bpy.ops.mask.add_feather_vertex](add_feather_vertex.md) (RNA typed property; macro/operation execution not tested).
- [`MASK_OT_slide_point` → bpy.ops.mask.slide_point](slide_point.md) (RNA typed property; macro/operation execution not tested).

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.mask.html#bpy.ops.mask.add_feather_vertex_slide). Individual endpoint not verified.
