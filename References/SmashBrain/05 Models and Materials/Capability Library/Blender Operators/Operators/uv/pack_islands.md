---
title: "bpy.ops.uv.pack_islands"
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

# bpy.ops.uv.pack_islands

Related: [uv namespace](../../Namespaces/uv.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Transform all islands so that they fill up the UV/UDIM space as much as possible

| Identity | Captured value |
| --- | --- |
| RNA identifier | `UV_OT_pack_islands` |
| Display name | Pack Islands |
| RNA base | `OperatorProperties` |
| Keyword-property records | 10 |

## Parameters

### `udim_source` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Pack to" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "CLOSEST_UDIM" |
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
| `CLOSEST_UDIM` | Closest UDIM | 0 | Pack islands to closest UDIM |
| `ACTIVE_UDIM` | Active UDIM | 1 | Pack islands to active UDIM image tile or UDIM grid tile where 2D cursor is located |
| `ORIGINAL_AABB` | Original bounding box | 2 | Pack to starting bounding box of islands |

### `rotate` — BOOLEAN

Rotate islands to improve layout

| Metadata | Value |
| --- | --- |
| `name` | "Rotate" |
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

### `rotate_method` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Rotation Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ANY" |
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
| `ANY` | Any | 5 | Any angle is allowed for rotation |
| `CARDINAL` | Cardinal | 4 | Only 90 degree rotations are allowed |
| `AXIS_ALIGNED` | Axis-aligned | 1 | Rotated to a minimal rectangle, either vertical or horizontal |
| `AXIS_ALIGNED_X` | Axis-aligned (Horizontal) | 2 | Rotate islands to be aligned horizontally |
| `AXIS_ALIGNED_Y` | Axis-aligned (Vertical) | 3 | Rotate islands to be aligned vertically |

### `scale` — BOOLEAN

Scale islands to fill unit square

| Metadata | Value |
| --- | --- |
| `name` | "Scale" |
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

### `merge_overlap` — BOOLEAN

Overlapping islands stick together

| Metadata | Value |
| --- | --- |
| `name` | "Merge Overlapping" |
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

### `margin_method` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Margin Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SCALED" |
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
| `SCALED` | Scaled | 0 | Use scale of existing UVs to multiply margin |
| `ADD` | Add | 1 | Just add the margin, ignoring any UV scale |
| `FRACTION` | Fraction | 2 | Specify a precise fraction of final UV output |

### `margin` — FLOAT

Space between islands

| Metadata | Value |
| --- | --- |
| `name` | "Margin" |
| `subtype` | "FACTOR" |
| `unit` | "NONE" |
| `default` | 0.0010000000474974513 |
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

### `pin` — BOOLEAN

Constrain islands containing any pinned UV's

| Metadata | Value |
| --- | --- |
| `name` | "Lock Pinned Islands" |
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

### `pin_method` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Pin Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "LOCKED" |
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
| `SCALE` | Scale | 4 | Pinned islands won't rescale |
| `ROTATION` | Rotation | 2 | Pinned islands won't rotate |
| `ROTATION_SCALE` | Rotation and Scale | 3 | Pinned islands will translate only |
| `LOCKED` | All | 5 | Pinned islands are locked in place |

### `shape_method` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Shape Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "CONCAVE" |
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
| `CONCAVE` | Exact Shape (Concave) | 2 | Uses exact geometry |
| `CONVEX` | Boundary Shape (Convex) | 1 | Uses convex hull |
| `AABB` | Bounding Box | 0 | Uses bounding boxes |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.uv.html#bpy.ops.uv.pack_islands). Individual endpoint not verified.
