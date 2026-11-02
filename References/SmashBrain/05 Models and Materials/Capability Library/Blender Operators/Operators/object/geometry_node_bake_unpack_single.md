---
title: "bpy.ops.object.geometry_node_bake_unpack_single"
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

# bpy.ops.object.geometry_node_bake_unpack_single

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Unpack baked data from the .blend file to disk

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_geometry_node_bake_unpack_single` |
| Display name | Unpack Geometry Node Bake |
| RNA base | `OperatorProperties` |
| Keyword-property records | 4 |

## Parameters

### `session_uid` — INT

Session UID of the data-block to use by the operator

| Metadata | Value |
| --- | --- |
| `name` | "Session UID" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0 |
| `hard_min` | -2147483648 |
| `hard_max` | 2147483647 |
| `soft_min` | -2147483648 |
| `soft_max` | 2147483647 |
| `step` | 1 |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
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

### `modifier_name` — STRING

Name of the modifier that contains the node

| Metadata | Value |
| --- | --- |
| `name` | "Modifier Name" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "" |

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
  "is_never_none": true,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

### `bake_id` — INT

Nested node id of the node

| Metadata | Value |
| --- | --- |
| `name` | "Bake ID" |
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

### `method` — ENUM

How to unpack

| Metadata | Value |
| --- | --- |
| `name` | "Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "USE_LOCAL" |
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
| `USE_LOCAL` | Use bake from current directory (create when necessary) | 5 |  |
| `WRITE_LOCAL` | Write bake to current directory (overwrite existing bake) | 4 |  |
| `USE_ORIGINAL` | Use bake in original location (create when necessary) | 6 |  |
| `WRITE_ORIGINAL` | Write bake to original location (overwrite existing file) | 3 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.geometry_node_bake_unpack_single). Individual endpoint not verified.
