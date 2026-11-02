---
title: "bpy.ops.mesh.loopcut"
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

# bpy.ops.mesh.loopcut

Related: [mesh namespace](../../Namespaces/mesh.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add a new loop between existing loops

| Identity | Captured value |
| --- | --- |
| RNA identifier | `MESH_OT_loopcut` |
| Display name | Loop Cut |
| RNA base | `OperatorProperties` |
| Keyword-property records | 6 |

## Parameters

### `number_cuts` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Number of Cuts" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 1 |
| `hard_max` | 1000000 |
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
  "is_skip_save": true,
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

### `smoothness` — FLOAT

Smoothness factor

| Metadata | Value |
| --- | --- |
| `name` | "Smoothness" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.0 |
| `hard_min` | -1000.0 |
| `hard_max` | 1000.0 |
| `soft_min` | -4.0 |
| `soft_max` | 4.0 |
| `step` | 1.0 |
| `precision` | 3 |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": true,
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

### `falloff` — ENUM

Falloff type of the feather

| Metadata | Value |
| --- | --- |
| `name` | "Falloff" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "INVERSE_SQUARE" |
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
| `SMOOTH` | Smooth | 0 | Smooth falloff |
| `SPHERE` | Sphere | 1 | Spherical falloff |
| `ROOT` | Root | 2 | Root falloff |
| `INVERSE_SQUARE` | Inverse Square | 7 | Inverse Square falloff |
| `SHARP` | Sharp | 3 | Sharp falloff |
| `LINEAR` | Linear | 4 | Linear falloff |

### `object_index` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Object Index" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | -1 |
| `hard_min` | -1 |
| `hard_max` | 2147483647 |
| `soft_min` | 0 |
| `soft_max` | 2147483647 |
| `step` | 1 |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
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

### `edge_index` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Edge Index" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | -1 |
| `hard_min` | -1 |
| `hard_max` | 2147483647 |
| `soft_min` | 0 |
| `soft_max` | 2147483647 |
| `step` | 1 |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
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

### `mesh_select_mode_init` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_array` | [false, false, false] |
| `array_length` | 3 |
| `array_dimensions` | [3, 0, 0] |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.mesh.html#bpy.ops.mesh.loopcut). Individual endpoint not verified.
