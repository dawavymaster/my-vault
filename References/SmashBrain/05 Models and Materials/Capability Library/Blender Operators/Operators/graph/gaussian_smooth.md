---
title: "bpy.ops.graph.gaussian_smooth"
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

# bpy.ops.graph.gaussian_smooth

Related: [graph namespace](../../Namespaces/graph.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Smooth the curve using a Gaussian filter

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GRAPH_OT_gaussian_smooth` |
| Display name | Gaussian Smooth |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `factor` — FLOAT

How much to blend to the default value

| Metadata | Value |
| --- | --- |
| `name` | "Factor" |
| `subtype` | "FACTOR" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 0.0 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.0 |
| `soft_max` | 1.0 |
| `step` | 1.0 |
| `precision` | 3 |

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

### `sigma` — FLOAT

The shape of the gaussian distribution, lower values make it sharper

| Metadata | Value |
| --- | --- |
| `name` | "Sigma" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.33000001311302185 |
| `hard_min` | 0.0010000000474974513 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.0010000000474974513 |
| `soft_max` | 100.0 |
| `step` | 1.0 |
| `precision` | 3 |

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

### `filter_width` — INT

How far to each side the operator will average the key values

| Metadata | Value |
| --- | --- |
| `name` | "Filter Width" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 6 |
| `hard_min` | 1 |
| `hard_max` | 64 |
| `soft_min` | 1 |
| `soft_max` | 32 |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.graph.html#bpy.ops.graph.gaussian_smooth). Individual endpoint not verified.
