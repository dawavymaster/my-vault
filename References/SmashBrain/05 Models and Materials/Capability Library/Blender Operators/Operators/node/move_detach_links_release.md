---
title: "bpy.ops.node.move_detach_links_release"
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

# bpy.ops.node.move_detach_links_release

Related: [node namespace](../../Namespaces/node.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Move a node to detach links

| Identity | Captured value |
| --- | --- |
| RNA identifier | `NODE_OT_move_detach_links_release` |
| Display name | Detach |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `NODE_OT_links_detach` — POINTER

Remove all links to selected nodes, and try to connect neighbor nodes together

| Metadata | Value |
| --- | --- |
| `name` | "Detach Links" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "NODE_OT_links_detach" |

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

### `NODE_OT_translate_attach` — POINTER

Move nodes and attach to frame

| Metadata | Value |
| --- | --- |
| `name` | "Move and Attach" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "NODE_OT_translate_attach" |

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

- [`NODE_OT_links_detach` → bpy.ops.node.links_detach](links_detach.md) (RNA typed property; macro/operation execution not tested).
- [`NODE_OT_translate_attach` → bpy.ops.node.translate_attach](translate_attach.md) (RNA typed property; macro/operation execution not tested).

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.node.html#bpy.ops.node.move_detach_links_release). Individual endpoint not verified.
