---
title: "bpy.ops.object.datalayout_transfer"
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

# bpy.ops.object.datalayout_transfer

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Transfer layout of data layer(s) from active to selected meshes

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_datalayout_transfer` |
| Display name | Transfer Mesh Data Layout |
| RNA base | `OperatorProperties` |
| Keyword-property records | 5 |

## Parameters

### `modifier` — STRING

Name of the modifier to edit

| Metadata | Value |
| --- | --- |
| `name` | "Modifier" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "" |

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
  "is_never_none": true,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

### `data_type` — ENUM

Which data to transfer

**Unresolved enum default:** not-in-static-enum. The extracted value below is metadata, not a recommended executable argument.

| Metadata | Value |
| --- | --- |
| `name` | "Data Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "" |
| `default_validation` | "not-in-static-enum" |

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
| `VGROUP_WEIGHTS` | Vertex Group(s) | 1 | Transfer active or all vertex groups |
| `BEVEL_WEIGHT_VERT` | Bevel Weight | 8 | Transfer bevel weights |
| `COLOR_VERTEX` | Colors | 134283264 | Color Attributes |
| `SHARP_EDGE` | Sharp | 256 | Transfer sharp mark |
| `SEAM` | UV Seam | 512 | Transfer UV seam mark |
| `CREASE` | Subdivision Crease | 1024 | Transfer crease values |
| `BEVEL_WEIGHT_EDGE` | Bevel Weight | 2048 | Transfer bevel weights |
| `FREESTYLE_EDGE` | Freestyle Mark | 4096 | Transfer Freestyle edge mark |
| `CUSTOM_NORMAL` | Custom Normals | 131072 | Transfer custom normals |
| `COLOR_CORNER` | Colors | 805306368 | Color Attributes |
| `UV` | UVs | 16777216 | Transfer UV layers |
| `SMOOTH` | Smooth | 33554432 | Transfer flat/smooth mark |
| `FREESTYLE_FACE` | Freestyle Mark | 67108864 | Transfer Freestyle face mark |

### `use_delete` — BOOLEAN

Also delete some data layers from destination if necessary, so that it matches exactly source

| Metadata | Value |
| --- | --- |
| `name` | "Exact Match" |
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

### `layers_select_src` — ENUM

Which layers to transfer, in case of multi-layers types

| Metadata | Value |
| --- | --- |
| `name` | "Source Layers Selection" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ACTIVE" |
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
| `ACTIVE` | Active Layer | -1 | Only transfer active data layer |
| `ALL` | All Layers | -2 | Transfer all data layers |
| `BONE_SELECT` | Selected Pose Bones | -257 | Transfer all vertex groups used by selected pose bones |
| `BONE_DEFORM` | Deform Pose Bones | -258 | Transfer all vertex groups used by deform bones |

### `layers_select_dst` — ENUM

How to match source and destination layers

| Metadata | Value |
| --- | --- |
| `name` | "Destination Layers Matching" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ACTIVE" |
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
| `ACTIVE` | Active Layer | -1 | Affect active data layer of all targets |
| `NAME` | By Name | -2 | Match target data layers to affect by name |
| `INDEX` | By Order | -3 | Match target data layers to affect by order (indices) |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.datalayout_transfer). Individual endpoint not verified.
