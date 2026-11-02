---
title: "bpy.ops.node.add_foreach_geometry_element_zone"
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

# bpy.ops.node.add_foreach_geometry_element_zone

Related: [node namespace](../../Namespaces/node.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add a For Each Geometry Element zone that allows executing nodes e.g. for each vertex separately

| Identity | Captured value |
| --- | --- |
| RNA identifier | `NODE_OT_add_foreach_geometry_element_zone` |
| Display name | Add For Each Geometry Element Zone |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `use_transform` — BOOLEAN

Start transform operator after inserting the node

| Metadata | Value |
| --- | --- |
| `name` | "Use Transform" |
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

### `settings` — COLLECTION

Settings to be applied on the newly created node

| Metadata | Value |
| --- | --- |
| `name` | "Settings" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "NodeSetting" |

Property flags (not operator registration options):

```json
{
  "is_readonly": true,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": true,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

### `offset` — FLOAT

Offset of nodes from the cursor when added

| Metadata | Value |
| --- | --- |
| `name` | "Offset" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_array` | [150.0, 0.0] |
| `array_length` | 2 |
| `array_dimensions` | [2, 0, 0] |
| `hard_min` | -3.4028234663852886e+38 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | -3.4028234663852886e+38 |
| `soft_max` | 3.4028234663852886e+38 |
| `step` | 3.0 |
| `precision` | 2 |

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
  "is_array": true
}
```

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.node.html#bpy.ops.node.add_foreach_geometry_element_zone). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/node.py](../../Sources/scripts/startup/bl_operators/node.py), class `NODE_OT_add_foreach_geometry_element_zone`, line 225; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
