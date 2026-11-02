---
title: "bpy.ops.graph.equalize_handles"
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

# bpy.ops.graph.equalize_handles

Related: [graph namespace](../../Namespaces/graph.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Ensure selected keyframes' handles have equal length, optionally making them horizontal. Automatic, Automatic Clamped, or Vector handle types will be converted to Aligned

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GRAPH_OT_equalize_handles` |
| Display name | Equalize Handles |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `side` — ENUM

Side of the keyframes' Bézier handles to affect

| Metadata | Value |
| --- | --- |
| `name` | "Side" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "LEFT" |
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
| `LEFT` | Left | 1 | Equalize selected keyframes' left handles |
| `RIGHT` | Right | 2 | Equalize selected keyframes' right handles |
| `BOTH` | Both | 3 | Equalize both of a keyframe's handles |

### `handle_length` — FLOAT

Length to make selected keyframes' Bézier handles

| Metadata | Value |
| --- | --- |
| `name` | "Handle Length" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 5.0 |
| `hard_min` | 0.10000000149011612 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 1.0 |
| `soft_max` | 50.0 |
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

### `flatten` — BOOLEAN

Make the values of the selected keyframes' handles the same as their respective keyframes

| Metadata | Value |
| --- | --- |
| `name` | "Flatten" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.graph.html#bpy.ops.graph.equalize_handles). Individual endpoint not verified.
