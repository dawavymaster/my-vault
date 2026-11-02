---
title: "bpy.ops.object.bake"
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

# bpy.ops.object.bake

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Bake image textures of selected objects

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_bake` |
| Display name | Bake |
| RNA base | `OperatorProperties` |
| Keyword-property records | 22 |

## Parameters

### `type` — ENUM

Type of pass to bake, some of them may not be supported by the current render engine

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "COMBINED" |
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
| `COMBINED` | Combined | 1 |  |
| `AO` | Ambient Occlusion | 64 |  |
| `SHADOW` | Shadow | 32 |  |
| `POSITION` | Position | 128 |  |
| `NORMAL` | Normal | 256 |  |
| `UV` | UV | 4096 |  |
| `ROUGHNESS` | ROUGHNESS | -2147483648 |  |
| `EMIT` | Emit | 65536 |  |
| `ENVIRONMENT` | Environment | 131072 |  |
| `DIFFUSE` | Diffuse | 2097152 |  |
| `GLOSSY` | Glossy | 16777216 |  |
| `TRANSMISSION` | Transmission | 134217728 |  |

### `pass_filter` — ENUM

Filter to combined, diffuse, glossy, transmission and subsurface passes

| Metadata | Value |
| --- | --- |
| `name` | "Pass Filter" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_flag` | [] |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": true,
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
| `NONE` | None | 0 |  |
| `EMIT` | Emit | 2 |  |
| `DIRECT` | Direct | 64 |  |
| `INDIRECT` | Indirect | 128 |  |
| `COLOR` | Color | 256 |  |
| `DIFFUSE` | Diffuse | 4 |  |
| `GLOSSY` | Glossy | 8 |  |
| `TRANSMISSION` | Transmission | 16 |  |

### `filepath` — STRING

Image filepath to use when saving externally

| Metadata | Value |
| --- | --- |
| `name` | "File Path" |
| `subtype` | "FILE_PATH" |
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

### `width` — INT

Horizontal dimension of the baking map (external only)

| Metadata | Value |
| --- | --- |
| `name` | "Width" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 512 |
| `hard_min` | 1 |
| `hard_max` | 2147483647 |
| `soft_min` | 64 |
| `soft_max` | 4096 |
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

### `height` — INT

Vertical dimension of the baking map (external only)

| Metadata | Value |
| --- | --- |
| `name` | "Height" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 512 |
| `hard_min` | 1 |
| `hard_max` | 2147483647 |
| `soft_min` | 64 |
| `soft_max` | 4096 |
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

### `margin` — INT

Extends the baked result as a post process filter

| Metadata | Value |
| --- | --- |
| `name` | "Margin" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 16 |
| `hard_min` | 0 |
| `hard_max` | 2147483647 |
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

### `margin_type` — ENUM

Which algorithm to use to generate the margin

| Metadata | Value |
| --- | --- |
| `name` | "Margin Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "EXTEND" |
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
| `ADJACENT_FACES` | Adjacent Faces | 0 | Use pixels from adjacent faces across UV seams |
| `EXTEND` | Extend | 1 | Extend border pixels outwards |

### `use_selected_to_active` — BOOLEAN

Bake shading on the surface of selected objects to the active object

| Metadata | Value |
| --- | --- |
| `name` | "Selected to Active" |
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

### `max_ray_distance` — FLOAT

The maximum ray distance for matching points between the active and selected objects. If zero, there is no limit

| Metadata | Value |
| --- | --- |
| `name` | "Max Ray Distance" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.0 |
| `hard_min` | 0.0 |
| `hard_max` | 3.4028234663852886e+38 |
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

### `cage_extrusion` — FLOAT

Inflate the active object by the specified distance for baking. This helps matching to points nearer to the outside of the selected object meshes

| Metadata | Value |
| --- | --- |
| `name` | "Cage Extrusion" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.0 |
| `hard_min` | 0.0 |
| `hard_max` | 3.4028234663852886e+38 |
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

### `cage_object` — STRING

Object to use as cage, instead of calculating the cage from the active object with cage extrusion

| Metadata | Value |
| --- | --- |
| `name` | "Cage Object" |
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

### `normal_space` — ENUM

Choose normal space for baking

| Metadata | Value |
| --- | --- |
| `name` | "Normal Space" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "TANGENT" |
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
| `OBJECT` | Object | 2 | Bake the normals in object space |
| `TANGENT` | Tangent | 3 | Bake the normals in tangent space |

### `normal_r` — ENUM

Axis to bake in red channel

| Metadata | Value |
| --- | --- |
| `name` | "R" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "POS_X" |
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
| `POS_X` | +X | 0 |  |
| `POS_Y` | +Y | 1 |  |
| `POS_Z` | +Z | 2 |  |
| `NEG_X` | -X | 3 |  |
| `NEG_Y` | -Y | 4 |  |
| `NEG_Z` | -Z | 5 |  |

### `normal_g` — ENUM

Axis to bake in green channel

| Metadata | Value |
| --- | --- |
| `name` | "G" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "POS_Y" |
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
| `POS_X` | +X | 0 |  |
| `POS_Y` | +Y | 1 |  |
| `POS_Z` | +Z | 2 |  |
| `NEG_X` | -X | 3 |  |
| `NEG_Y` | -Y | 4 |  |
| `NEG_Z` | -Z | 5 |  |

### `normal_b` — ENUM

Axis to bake in blue channel

| Metadata | Value |
| --- | --- |
| `name` | "B" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "POS_Z" |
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
| `POS_X` | +X | 0 |  |
| `POS_Y` | +Y | 1 |  |
| `POS_Z` | +Z | 2 |  |
| `NEG_X` | -X | 3 |  |
| `NEG_Y` | -Y | 4 |  |
| `NEG_Z` | -Z | 5 |  |

### `target` — ENUM

Where to output the baked map

| Metadata | Value |
| --- | --- |
| `name` | "Target" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "IMAGE_TEXTURES" |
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
| `IMAGE_TEXTURES` | Image Textures | 0 | Bake to image data-blocks associated with active image texture nodes in materials |
| `VERTEX_COLORS` | Active Color Attribute | 1 | Bake to the active color attribute on meshes |

### `save_mode` — ENUM

Where to save baked image textures

| Metadata | Value |
| --- | --- |
| `name` | "Save Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "INTERNAL" |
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
| `INTERNAL` | Internal | 0 | Save the baking map in an internal image data-block |
| `EXTERNAL` | External | 1 | Save the baking map in an external file |

### `use_clear` — BOOLEAN

Clear images before baking (only for internal saving)

| Metadata | Value |
| --- | --- |
| `name` | "Clear" |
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

### `use_cage` — BOOLEAN

Cast rays to active object from a cage

| Metadata | Value |
| --- | --- |
| `name` | "Cage" |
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

### `use_split_materials` — BOOLEAN

Split baked maps per material, using material name in output file (external only)

| Metadata | Value |
| --- | --- |
| `name` | "Split Materials" |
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

### `use_automatic_name` — BOOLEAN

Automatically name the output file with the pass type

| Metadata | Value |
| --- | --- |
| `name` | "Automatic Name" |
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

### `uv_layer` — STRING

UV layer to override active

| Metadata | Value |
| --- | --- |
| `name` | "UV Layer" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.bake). Individual endpoint not verified.
