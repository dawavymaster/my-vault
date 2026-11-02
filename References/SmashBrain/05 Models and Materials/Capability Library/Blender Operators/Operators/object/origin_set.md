---
title: "bpy.ops.object.origin_set"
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

# bpy.ops.object.origin_set

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Set the object's origin, by either moving the data, or set to center of data, or use 3D cursor

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_origin_set` |
| Display name | Set Origin |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "GEOMETRY_ORIGIN" |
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
| `GEOMETRY_ORIGIN` | Geometry to Origin | 0 | Move object geometry to object origin |
| `ORIGIN_GEOMETRY` | Origin to Geometry | 1 | Calculate the center of geometry based on the current pivot point (median, otherwise bounding box) |
| `ORIGIN_CURSOR` | Origin to 3D Cursor | 2 | Move object origin to position of the 3D cursor |
| `ORIGIN_CENTER_OF_MASS` | Origin to Center of Mass (Surface) | 3 | Calculate the center of mass from the surface area |
| `ORIGIN_CENTER_OF_VOLUME` | Origin to Center of Mass (Volume) | 4 | Calculate the center of mass from the volume (must be manifold geometry with consistent normals) |

### `center` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Center" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "MEDIAN" |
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
| `MEDIAN` | Median Center | 3 |  |
| `BOUNDS` | Bounds Center | 0 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.origin_set). Individual endpoint not verified.
