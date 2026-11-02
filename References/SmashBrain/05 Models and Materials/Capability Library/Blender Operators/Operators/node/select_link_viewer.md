---
title: "bpy.ops.node.select_link_viewer"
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

# bpy.ops.node.select_link_viewer

Related: [node namespace](../../Namespaces/node.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Select node and link it to a viewer node

| Identity | Captured value |
| --- | --- |
| RNA identifier | `NODE_OT_select_link_viewer` |
| Display name | Link Viewer |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `NODE_OT_select` — POINTER

Select the node under the cursor

| Metadata | Value |
| --- | --- |
| `name` | "Select" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "NODE_OT_select" |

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

### `NODE_OT_link_viewer` — POINTER

Link to viewer node

| Metadata | Value |
| --- | --- |
| `name` | "Link to Viewer Node" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "NODE_OT_link_viewer" |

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

- [`NODE_OT_select` → bpy.ops.node.select](select.md) (RNA typed property; macro/operation execution not tested).
- [`NODE_OT_link_viewer` → bpy.ops.node.link_viewer](link_viewer.md) (RNA typed property; macro/operation execution not tested).

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.node.html#bpy.ops.node.select_link_viewer). Individual endpoint not verified.
