---
title: "bpy.ops.mesh.bridge_edge_loops"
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

# bpy.ops.mesh.bridge_edge_loops

Related: [mesh namespace](../../Namespaces/mesh.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Create a bridge of faces between two or more selected edge loops

| Identity | Captured value |
| --- | --- |
| RNA identifier | `MESH_OT_bridge_edge_loops` |
| Display name | Bridge Edge Loops |
| RNA base | `OperatorProperties` |
| Keyword-property records | 9 |

## Parameters

### `type` — ENUM

Method of bridging multiple loops

| Metadata | Value |
| --- | --- |
| `name` | "Connect Loops" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SINGLE" |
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
| `SINGLE` | Open Loop | 0 |  |
| `CLOSED` | Closed Loop | 1 |  |
| `PAIRS` | Loop Pairs | 2 |  |

### `use_merge` — BOOLEAN

Merge rather than creating faces

| Metadata | Value |
| --- | --- |
| `name` | "Merge" |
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

### `merge_factor` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Merge Factor" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.5 |
| `hard_min` | 0.0 |
| `hard_max` | 1.0 |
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

### `twist_offset` — INT

Twist offset for closed loops

| Metadata | Value |
| --- | --- |
| `name` | "Twist" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0 |
| `hard_min` | -1000 |
| `hard_max` | 1000 |
| `soft_min` | -1000 |
| `soft_max` | 1000 |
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

### `number_cuts` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Number of Cuts" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0 |
| `hard_min` | 0 |
| `hard_max` | 1000 |
| `soft_min` | 0 |
| `soft_max` | 64 |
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

### `interpolation` — ENUM

Interpolation method

| Metadata | Value |
| --- | --- |
| `name` | "Interpolation" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "PATH" |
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
| `LINEAR` | Linear | 0 |  |
| `PATH` | Blend Path | 1 |  |
| `SURFACE` | Blend Surface | 2 |  |

### `smoothness` — FLOAT

Smoothness factor

| Metadata | Value |
| --- | --- |
| `name` | "Smoothness" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 0.0 |
| `hard_max` | 1000.0 |
| `soft_min` | 0.0 |
| `soft_max` | 2.0 |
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

### `profile_shape_factor` — FLOAT

How much intermediary new edges are shrunk/expanded

| Metadata | Value |
| --- | --- |
| `name` | "Profile Factor" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.0 |
| `hard_min` | -1000.0 |
| `hard_max` | 1000.0 |
| `soft_min` | -2.0 |
| `soft_max` | 2.0 |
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

### `profile_shape` — ENUM

Shape of the profile

| Metadata | Value |
| --- | --- |
| `name` | "Profile Shape" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SMOOTH" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.mesh.html#bpy.ops.mesh.bridge_edge_loops). Individual endpoint not verified.
