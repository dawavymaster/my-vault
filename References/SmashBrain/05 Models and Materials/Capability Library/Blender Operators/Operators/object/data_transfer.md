---
title: "bpy.ops.object.data_transfer"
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

# bpy.ops.object.data_transfer

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Transfer data layer(s) (weights, edge sharp, etc.) from active to selected meshes

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_data_transfer` |
| Display name | Transfer Mesh Data |
| RNA base | `OperatorProperties` |
| Keyword-property records | 18 |

## Parameters

### `use_reverse_transfer` — BOOLEAN

Transfer from selected objects to active one

| Metadata | Value |
| --- | --- |
| `name` | "Reverse Transfer" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | false |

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

### `use_freeze` — BOOLEAN

Prevent changes to settings to re-run the operator, handy to change several things at once with heavy geometry

| Metadata | Value |
| --- | --- |
| `name` | "Freeze Operator" |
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

### `use_create` — BOOLEAN

Add data layers on destination meshes if needed

| Metadata | Value |
| --- | --- |
| `name` | "Create Data" |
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

### `vert_mapping` — ENUM

Method used to map source vertices to destination ones

| Metadata | Value |
| --- | --- |
| `name` | "Vertex Mapping" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NEAREST" |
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
| `TOPOLOGY` | Topology | 251658240 | Copy from identical topology meshes |
| `NEAREST` | Nearest Vertex | 16777488 | Copy from closest vertex |
| `EDGE_NEAREST` | Nearest Edge Vertex | 16777504 | Copy from closest vertex of closest edge |
| `EDGEINTERP_NEAREST` | Nearest Edge Interpolated | 16778528 | Copy from interpolated values of vertices from closest point on closest edge |
| `POLY_NEAREST` | Nearest Face Vertex | 16777600 | Copy from closest vertex of closest face |
| `POLYINTERP_NEAREST` | Nearest Face Interpolated | 16778624 | Copy from interpolated values of vertices from closest point on closest face |
| `POLYINTERP_VNORPROJ` | Projected Face Interpolated | 16778880 | Copy from interpolated values of vertices from point on closest face hit by normal-projection |

### `edge_mapping` — ENUM

Method used to map source edges to destination ones

| Metadata | Value |
| --- | --- |
| `name` | "Edge Mapping" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NEAREST" |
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
| `TOPOLOGY` | Topology | 251658240 | Copy from identical topology meshes |
| `VERT_NEAREST` | Nearest Vertices | 33554704 | Copy from most similar edge (edge which vertices are the closest of destination edge's ones) |
| `NEAREST` | Nearest Edge | 33554720 | Copy from closest edge (using midpoints) |
| `POLY_NEAREST` | Nearest Face Edge | 33554816 | Copy from closest edge of closest face (using midpoints) |
| `EDGEINTERP_VNORPROJ` | Projected Edge Interpolated | 33555984 | Interpolate all source edges hit by the projection of destination one along its own normal (from vertices) |

### `loop_mapping` — ENUM

Method used to map source faces' corners to destination ones

| Metadata | Value |
| --- | --- |
| `name` | "Face Corner Mapping" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NEAREST_POLYNOR" |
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
| `TOPOLOGY` | Topology | 251658240 | Copy from identical topology meshes |
| `NEAREST_NORMAL` | Nearest Corner and Best Matching Normal | 67111248 | Copy from nearest corner which has the best matching normal |
| `NEAREST_POLYNOR` | Nearest Corner and Best Matching Face Normal | 67111312 | Copy from nearest corner which has the face with the best matching normal to destination corner's face one |
| `NEAREST_POLY` | Nearest Corner of Nearest Face | 67109248 | Copy from nearest corner of nearest face |
| `POLYINTERP_NEAREST` | Nearest Face Interpolated | 67110272 | Copy from interpolated corners of the nearest source face |
| `POLYINTERP_LNORPROJ` | Projected Face Interpolated | 67110528 | Copy from interpolated corners of the source face hit by corner normal projection |

### `poly_mapping` — ENUM

Method used to map source faces to destination ones

| Metadata | Value |
| --- | --- |
| `name` | "Face Mapping" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NEAREST" |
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
| `TOPOLOGY` | Topology | 251658240 | Copy from identical topology meshes |
| `NEAREST` | Nearest Face | 134218112 | Copy from nearest face (using center points) |
| `NORMAL` | Best Normal-Matching | 134219904 | Copy from source face which normal is the closest to destination one |
| `POLYINTERP_PNORPROJ` | Projected Face Interpolated | 134219392 | Interpolate all source polygons intersected by the projection of destination one along its own normal |

### `use_auto_transform` — BOOLEAN

Automatically compute transformation to get the best possible match between source and destination meshes.
Warning: Results will never be as good as manual matching of objects

| Metadata | Value |
| --- | --- |
| `name` | "Auto Transform" |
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

### `use_object_transform` — BOOLEAN

Evaluate source and destination meshes in global space

| Metadata | Value |
| --- | --- |
| `name` | "Object Transform" |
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

### `use_max_distance` — BOOLEAN

Source elements must be closer than given distance from destination one

| Metadata | Value |
| --- | --- |
| `name` | "Only Neighbor Geometry" |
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

### `max_distance` — FLOAT

Maximum allowed distance between source and destination element, for non-topology mappings

| Metadata | Value |
| --- | --- |
| `name` | "Max Distance" |
| `subtype` | "DISTANCE" |
| `unit` | "LENGTH" |
| `default` | 1.0 |
| `hard_min` | 0.0 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.0 |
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

### `ray_radius` — FLOAT

'Width' of rays (especially useful when raycasting against vertices or edges)

| Metadata | Value |
| --- | --- |
| `name` | "Ray Radius" |
| `subtype` | "DISTANCE" |
| `unit` | "LENGTH" |
| `default` | 0.0 |
| `hard_min` | 0.0 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.0 |
| `soft_max` | 10.0 |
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

### `islands_precision` — FLOAT

Factor controlling precision of islands handling (the higher, the better the results)

| Metadata | Value |
| --- | --- |
| `name` | "Islands Precision" |
| `subtype` | "FACTOR" |
| `unit` | "NONE" |
| `default` | 0.10000000149011612 |
| `hard_min` | 0.0 |
| `hard_max` | 10.0 |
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

### `mix_mode` — ENUM

How to affect destination elements with source values

| Metadata | Value |
| --- | --- |
| `name` | "Mix Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "REPLACE" |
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
| `REPLACE` | Replace | 0 | Overwrite all elements' data |
| `ABOVE_THRESHOLD` | Above Threshold | 1 | Only replace destination elements where data is above given threshold (exact behavior depends on data type) |
| `BELOW_THRESHOLD` | Below Threshold | 2 | Only replace destination elements where data is below given threshold (exact behavior depends on data type) |
| `MIX` | Mix | 16 | Mix source value into destination one, using given threshold as factor |
| `ADD` | Add | 17 | Add source value to destination one, using given threshold as factor |
| `SUB` | Subtract | 18 | Subtract source value to destination one, using given threshold as factor |
| `MUL` | Multiply | 19 | Multiply source value to destination one, using given threshold as factor |

### `mix_factor` — FLOAT

Factor to use when applying data to destination (exact behavior depends on mix mode)

| Metadata | Value |
| --- | --- |
| `name` | "Mix Factor" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.data_transfer). Individual endpoint not verified.
