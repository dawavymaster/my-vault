---
title: "bpy.types.DataTransferModifier"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.DataTransferModifier.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.DataTransferModifier

[Archive index](../INDEX.md) · [Subject route](../Subjects/Modifiers.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [DataTransferModifier](https://docs.blender.org/api/4.4/bpy.types.DataTransferModifier.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `DataTransferModifier`
- Python name exposed in `bpy.types`: `DataTransferModifier`
- RNA display name: Data Transfer Modifier

Modifier transferring some data from a source mesh

## Structural relationships

RNA base: [Modifier](Modifier.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_modifier.cc:7236](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_modifier.cc#L7236) · [preserved source](../Sources/source/blender/makesrna/intern/rna_modifier.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property object

Object to transfer data from

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Object](Object.md)

### property use_object_transform

Evaluate source and destination meshes in global space

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property use_vert_data

Enable vertex data transfer

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_edge_data

Enable edge data transfer

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_loop_data

Enable face corner data transfer

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_poly_data

Enable face data transfer

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property data_types_verts

Which vertex data layers to transfer

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["VGROUP_WEIGHTS"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `VGROUP_WEIGHTS` | Vertex Groups | Transfer active or all vertex groups | 1 |
| `BEVEL_WEIGHT_VERT` | Bevel Weight | Transfer bevel weights | 8 |
| `COLOR_VERTEX` | Colors | Transfer color attributes | 134283264 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property data_types_edges

Which edge data layers to transfer

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["SHARP_EDGE"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `SHARP_EDGE` | Sharp | Transfer sharp mark | 256 |
| `SEAM` | UV Seam | Transfer UV seam mark | 512 |
| `CREASE` | Crease | Transfer subdivision crease values | 1024 |
| `BEVEL_WEIGHT_EDGE` | Bevel Weight | Transfer bevel weights | 2048 |
| `FREESTYLE_EDGE` | Freestyle | Transfer Freestyle edge mark | 4096 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property data_types_loops

Which face corner data layers to transfer

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["CUSTOM_NORMAL"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `CUSTOM_NORMAL` | Custom Normals | Transfer custom normals | 131072 |
| `COLOR_CORNER` | Colors | Transfer color attributes | 805306368 |
| `UV` | UVs | Transfer UV layers | 16777216 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property data_types_polys

Which face data layers to transfer

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["SMOOTH"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `SMOOTH` | Smooth | Transfer flat/smooth mark | 33554432 |
| `FREESTYLE_FACE` | Freestyle Mark | Transfer Freestyle face mark | 67108864 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property vert_mapping

Method used to map source vertices to destination ones

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NEAREST"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `TOPOLOGY` | Topology | Copy from identical topology meshes | 251658240 |
| `NEAREST` | Nearest Vertex | Copy from closest vertex | 16777488 |
| `EDGE_NEAREST` | Nearest Edge Vertex | Copy from closest vertex of closest edge | 16777504 |
| `EDGEINTERP_NEAREST` | Nearest Edge Interpolated | Copy from interpolated values of vertices from closest point on closest edge | 16778528 |
| `POLY_NEAREST` | Nearest Face Vertex | Copy from closest vertex of closest face | 16777600 |
| `POLYINTERP_NEAREST` | Nearest Face Interpolated | Copy from interpolated values of vertices from closest point on closest face | 16778624 |
| `POLYINTERP_VNORPROJ` | Projected Face Interpolated | Copy from interpolated values of vertices from point on closest face hit by normal-projection | 16778880 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property edge_mapping

Method used to map source edges to destination ones

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NEAREST"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `TOPOLOGY` | Topology | Copy from identical topology meshes | 251658240 |
| `VERT_NEAREST` | Nearest Vertices | Copy from most similar edge (edge which vertices are the closest of destination edge's ones) | 33554704 |
| `NEAREST` | Nearest Edge | Copy from closest edge (using midpoints) | 33554720 |
| `POLY_NEAREST` | Nearest Face Edge | Copy from closest edge of closest face (using midpoints) | 33554816 |
| `EDGEINTERP_VNORPROJ` | Projected Edge Interpolated | Interpolate all source edges hit by the projection of destination one along its own normal (from vertices) | 33555984 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property loop_mapping

Method used to map source faces' corners to destination ones

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NEAREST_POLYNOR"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `TOPOLOGY` | Topology | Copy from identical topology meshes | 251658240 |
| `NEAREST_NORMAL` | Nearest Corner and Best Matching Normal | Copy from nearest corner which has the best matching normal | 67111248 |
| `NEAREST_POLYNOR` | Nearest Corner and Best Matching Face Normal | Copy from nearest corner which has the face with the best matching normal to destination corner's face one | 67111312 |
| `NEAREST_POLY` | Nearest Corner of Nearest Face | Copy from nearest corner of nearest face | 67109248 |
| `POLYINTERP_NEAREST` | Nearest Face Interpolated | Copy from interpolated corners of the nearest source face | 67110272 |
| `POLYINTERP_LNORPROJ` | Projected Face Interpolated | Copy from interpolated corners of the source face hit by corner normal projection | 67110528 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property poly_mapping

Method used to map source faces to destination ones

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NEAREST"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `TOPOLOGY` | Topology | Copy from identical topology meshes | 251658240 |
| `NEAREST` | Nearest Face | Copy from nearest face (using center points) | 134218112 |
| `NORMAL` | Best Normal-Matching | Copy from source face which normal is the closest to destination one | 134219904 |
| `POLYINTERP_PNORPROJ` | Projected Face Interpolated | Interpolate all source polygons intersected by the projection of destination one along its own normal | 134219392 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_max_distance

Source elements must be closer than given distance from destination one

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property max_distance

Maximum allowed distance between source and destination element, for non-topology mappings

- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `unit`: `"LENGTH"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `100.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[]`

### property ray_radius

'Width' of rays (especially useful when raycasting against vertices or edges)

- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `unit`: `"LENGTH"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `10.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property islands_precision

Factor controlling precision of islands handling (typically, 0.1 should be enough, higher values can make things really slow)

- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `unit`: `"LENGTH"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property layers_vgroup_select_src

Which layers to transfer, in case of multi-layers types

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ALL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTIVE` | Active Layer | Only transfer active data layer | -1 |
| `ALL` | All Layers | Transfer all data layers | -2 |
| `BONE_SELECT` | Selected Pose Bones | Transfer all vertex groups used by selected pose bones | -257 |
| `BONE_DEFORM` | Deform Pose Bones | Transfer all vertex groups used by deform bones | -258 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property layers_vcol_vert_select_src

Which layers to transfer, in case of multi-layers types

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ALL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTIVE` | Active Layer | Only transfer active data layer | -1 |
| `ALL` | All Layers | Transfer all data layers | -2 |
| `BONE_SELECT` | Selected Pose Bones | Transfer all vertex groups used by selected pose bones | -257 |
| `BONE_DEFORM` | Deform Pose Bones | Transfer all vertex groups used by deform bones | -258 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property layers_vcol_loop_select_src

Which layers to transfer, in case of multi-layers types

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ALL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTIVE` | Active Layer | Only transfer active data layer | -1 |
| `ALL` | All Layers | Transfer all data layers | -2 |
| `BONE_SELECT` | Selected Pose Bones | Transfer all vertex groups used by selected pose bones | -257 |
| `BONE_DEFORM` | Deform Pose Bones | Transfer all vertex groups used by deform bones | -258 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property layers_uv_select_src

Which layers to transfer, in case of multi-layers types

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ALL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTIVE` | Active Layer | Only transfer active data layer | -1 |
| `ALL` | All Layers | Transfer all data layers | -2 |
| `BONE_SELECT` | Selected Pose Bones | Transfer all vertex groups used by selected pose bones | -257 |
| `BONE_DEFORM` | Deform Pose Bones | Transfer all vertex groups used by deform bones | -258 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property layers_vgroup_select_dst

How to match source and destination layers

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NAME"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTIVE` | Active Layer | Affect active data layer of all targets | -1 |
| `NAME` | By Name | Match target data layers to affect by name | -2 |
| `INDEX` | By Order | Match target data layers to affect by order (indices) | -3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property layers_vcol_vert_select_dst

How to match source and destination layers

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NAME"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTIVE` | Active Layer | Affect active data layer of all targets | -1 |
| `NAME` | By Name | Match target data layers to affect by name | -2 |
| `INDEX` | By Order | Match target data layers to affect by order (indices) | -3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property layers_vcol_loop_select_dst

How to match source and destination layers

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NAME"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTIVE` | Active Layer | Affect active data layer of all targets | -1 |
| `NAME` | By Name | Match target data layers to affect by name | -2 |
| `INDEX` | By Order | Match target data layers to affect by order (indices) | -3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property layers_uv_select_dst

How to match source and destination layers

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NAME"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ACTIVE` | Active Layer | Affect active data layer of all targets | -1 |
| `NAME` | By Name | Match target data layers to affect by name | -2 |
| `INDEX` | By Order | Match target data layers to affect by order (indices) | -3 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property mix_mode

How to affect destination elements with source values

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"REPLACE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `REPLACE` | Replace | Overwrite all elements' data | 0 |
| `ABOVE_THRESHOLD` | Above Threshold | Only replace destination elements where data is above given threshold (exact behavior depends on data type) | 1 |
| `BELOW_THRESHOLD` | Below Threshold | Only replace destination elements where data is below given threshold (exact behavior depends on data type) | 2 |
| `MIX` | Mix | Mix source value into destination one, using given threshold as factor | 16 |
| `ADD` | Add | Add source value to destination one, using given threshold as factor | 17 |
| `SUB` | Subtract | Subtract source value to destination one, using given threshold as factor | 18 |
| `MUL` | Multiply | Multiply source value to destination one, using given threshold as factor | 19 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property mix_factor

Factor to use when applying data to destination (exact behavior depends on mix mode, multiplied with weights from vertex group when defined)

- `type`: `"FLOAT"`
- `subtype`: `"FACTOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `1.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property vertex_group

Vertex group name for selecting the affected areas

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

### property invert_vertex_group

Invert vertex group influence

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [Modifier](Modifier.md): `execution_time`, `is_active`, `is_override_data`, `name`, `persistent_uid`, `show_expanded`, `show_in_editmode`, `show_on_cage`, `show_render`, `show_viewport`, `type`, `use_apply_on_spline`, `use_pin_to_last`.
No inherited functions are exposed in this snapshot.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of DataTransferModifier](../../../Capability%20Library/Blender%20Members/Types/DataTransferModifier/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
