---
title: "bpy.ops.uv.stitch"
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

# bpy.ops.uv.stitch

Related: [uv namespace](../../Namespaces/uv.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Stitch selected UV vertices by proximity

| Identity | Captured value |
| --- | --- |
| RNA identifier | `UV_OT_stitch` |
| Display name | Stitch |
| RNA base | `OperatorProperties` |
| Keyword-property records | 11 |

## Parameters

### `use_limit` — BOOLEAN

Stitch UVs within a specified limit distance

| Metadata | Value |
| --- | --- |
| `name` | "Use Limit" |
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

### `snap_islands` — BOOLEAN

Snap islands together (on edge stitch mode, rotates the islands too)

| Metadata | Value |
| --- | --- |
| `name` | "Snap Islands" |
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

### `limit` — FLOAT

Limit distance in normalized coordinates

| Metadata | Value |
| --- | --- |
| `name` | "Limit" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.009999999776482582 |
| `hard_min` | 0.0 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.0 |
| `soft_max` | 3.4028234663852886e+38 |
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

### `static_island` — INT

Island that stays in place when stitching islands

| Metadata | Value |
| --- | --- |
| `name` | "Static Island" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0 |
| `hard_min` | 0 |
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

### `active_object_index` — INT

Index of the active object

| Metadata | Value |
| --- | --- |
| `name` | "Active Object" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0 |
| `hard_min` | 0 |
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

### `midpoint_snap` — BOOLEAN

UVs are stitched at midpoint instead of at static island

| Metadata | Value |
| --- | --- |
| `name` | "Snap at Midpoint" |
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

### `clear_seams` — BOOLEAN

Clear seams of stitched edges

| Metadata | Value |
| --- | --- |
| `name` | "Clear Seams" |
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

### `mode` — ENUM

Use vertex or edge stitching

| Metadata | Value |
| --- | --- |
| `name` | "Operation Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "VERTEX" |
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
| `VERTEX` | Vertex | 0 |  |
| `EDGE` | Edge | 1 |  |

### `stored_mode` — ENUM

Use vertex or edge stitching

| Metadata | Value |
| --- | --- |
| `name` | "Stored Operation Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "VERTEX" |
| `default_validation` | "matches-static-enum-identifiers" |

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
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `VERTEX` | Vertex | 0 |  |
| `EDGE` | Edge | 1 |  |

### `selection` — COLLECTION

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Selection" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "SelectedUvElement" |

Property flags (not operator registration options):

```json
{
  "is_readonly": true,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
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

### `objects_selection_count` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Objects Selection Count" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_array` | [0, 0, 0, 0, 0, 0] |
| `array_length` | 6 |
| `array_dimensions` | [6, 0, 0] |
| `hard_min` | 0 |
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
  "is_array": true
}
```

## Typed relationships

- [`selection` → SelectedUvElement](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/SelectedUvElement.md) (RNA fixed type).

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.uv.html#bpy.ops.uv.stitch). Individual endpoint not verified.
