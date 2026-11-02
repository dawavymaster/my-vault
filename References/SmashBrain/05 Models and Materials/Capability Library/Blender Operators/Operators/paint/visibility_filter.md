---
title: "bpy.ops.paint.visibility_filter"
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

# bpy.ops.paint.visibility_filter

Related: [paint namespace](../../Namespaces/paint.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Edit the visibility of the current mesh

| Identity | Captured value |
| --- | --- |
| RNA identifier | `PAINT_OT_visibility_filter` |
| Display name | Visibility Filter |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `action` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Action" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "GROW" |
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
| `GROW` | Grow Visibility | 1 | Grow the visibility by one face based on mesh topology |
| `SHRINK` | Shrink Visibility | 0 | Shrink the visibility by one face based on mesh topology |

### `iterations` — INT

Number of times that the filter is going to be applied

| Metadata | Value |
| --- | --- |
| `name` | "Iterations" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 1 |
| `hard_max` | 100 |
| `soft_min` | 1 |
| `soft_max` | 100 |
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

### `auto_iteration_count` — BOOLEAN

Use an automatic number of iterations based on the number of vertices of the sculpt

| Metadata | Value |
| --- | --- |
| `name` | "Auto Iteration Count" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | true |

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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.paint.html#bpy.ops.paint.visibility_filter). Individual endpoint not verified.
