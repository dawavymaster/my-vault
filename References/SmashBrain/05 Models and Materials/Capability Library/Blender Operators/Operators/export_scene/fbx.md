---
title: "bpy.ops.export_scene.fbx"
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

# bpy.ops.export_scene.fbx

Related: [export_scene namespace](../../Namespaces/export_scene.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Write a FBX file

| Identity | Captured value |
| --- | --- |
| RNA identifier | `EXPORT_SCENE_OT_fbx` |
| Display name | Export FBX |
| RNA base | `OperatorProperties` |
| Keyword-property records | 42 |

## Parameters

### `filepath` — STRING

Filepath used for exporting the file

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

### `check_existing` — BOOLEAN

Check and warn on overwriting existing files

| Metadata | Value |
| --- | --- |
| `name` | "Check Existing" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | true |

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
  "is_animatable": false,
  "is_overridable": false,
  "is_array": false
}
```

### `filter_glob` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "filter_glob" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "*.fbx" |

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

### `use_selection` — BOOLEAN

Export selected and visible objects only

| Metadata | Value |
| --- | --- |
| `name` | "Selected Objects" |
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

### `use_visible` — BOOLEAN

Export visible objects only

| Metadata | Value |
| --- | --- |
| `name` | "Visible Objects" |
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

### `use_active_collection` — BOOLEAN

Export only objects from the active collection (and its children)

| Metadata | Value |
| --- | --- |
| `name` | "Active Collection" |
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

### `collection` — STRING

Export only objects from this collection (and its children)

| Metadata | Value |
| --- | --- |
| `name` | "Source Collection" |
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

### `global_scale` — FLOAT

Scale all data (Some importers do not support scaled armatures!)

| Metadata | Value |
| --- | --- |
| `name` | "Scale" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 0.0010000000474974513 |
| `hard_max` | 1000.0 |
| `soft_min` | 0.009999999776482582 |
| `soft_max` | 1000.0 |
| `step` | 3.0 |
| `precision` | 2 |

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

### `apply_unit_scale` — BOOLEAN

Take into account current Blender units settings (if unset, raw Blender Units values are used as-is)

| Metadata | Value |
| --- | --- |
| `name` | "Apply Unit" |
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

### `apply_scale_options` — ENUM

How to apply custom and units scalings in generated FBX file (Blender uses FBX scale to detect units on import, but many other applications do not handle the same way)

| Metadata | Value |
| --- | --- |
| `name` | "Apply Scalings" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "FBX_SCALE_NONE" |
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
| `FBX_SCALE_NONE` | All Local | 0 | Apply custom scaling and units scaling to each object transformation, FBX scale remains at 1.0 |
| `FBX_SCALE_UNITS` | FBX Units Scale | 1 | Apply custom scaling to each object transformation, and units scaling to FBX scale |
| `FBX_SCALE_CUSTOM` | FBX Custom Scale | 2 | Apply custom scaling to FBX scale, and units scaling to each object transformation |
| `FBX_SCALE_ALL` | FBX All | 3 | Apply custom scaling and units scaling to FBX scale |

### `use_space_transform` — BOOLEAN

Apply global space transform to the object rotations. When disabled only the axis space is written to the file and all object transforms are left as-is

| Metadata | Value |
| --- | --- |
| `name` | "Use Space Transform" |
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

### `bake_space_transform` — BOOLEAN

Bake space transform into object data, avoids getting unwanted rotations to objects when target space is not aligned with Blender's space (WARNING! experimental option, use at own risk, known to be broken with armatures/animations)

| Metadata | Value |
| --- | --- |
| `name` | "Apply Transform" |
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

### `object_types` — ENUM

Which kind of object to export

| Metadata | Value |
| --- | --- |
| `name` | "Object Types" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_flag` | ["ARMATURE", "CAMERA", "EMPTY", "LIGHT", "MESH", "OTHER"] |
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
  "is_animatable": false,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `EMPTY` | Empty | 1 |  |
| `CAMERA` | Camera | 2 |  |
| `LIGHT` | Lamp | 4 |  |
| `ARMATURE` | Armature | 8 | WARNING: not supported in dupli/group instances |
| `MESH` | Mesh | 16 |  |
| `OTHER` | Other | 32 | Other geometry types, like curve, metaball, etc. (converted to meshes) |

### `use_mesh_modifiers` — BOOLEAN

Apply modifiers to mesh objects (except Armature ones) - WARNING: prevents exporting shape keys

| Metadata | Value |
| --- | --- |
| `name` | "Apply Modifiers" |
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

### `use_mesh_modifiers_render` — BOOLEAN

Use render settings when applying modifiers to mesh objects (DISABLED in Blender 2.8)

| Metadata | Value |
| --- | --- |
| `name` | "Use Modifiers Render Setting" |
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

### `mesh_smooth_type` — ENUM

Export smoothing information (prefer 'Normals Only' option if your target importer understand split normals)

| Metadata | Value |
| --- | --- |
| `name` | "Smoothing" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "OFF" |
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
| `OFF` | Normals Only | 0 | Export only normals instead of writing edge or face smoothing data |
| `FACE` | Face | 1 | Write face smoothing |
| `EDGE` | Edge | 2 | Write edge smoothing |

### `colors_type` — ENUM

Export vertex color attributes

| Metadata | Value |
| --- | --- |
| `name` | "Vertex Colors" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SRGB" |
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
| `NONE` | None | 0 | Do not export color attributes |
| `SRGB` | sRGB | 1 | Export colors in sRGB color space |
| `LINEAR` | Linear | 2 | Export colors in linear color space |

### `prioritize_active_color` — BOOLEAN

Make sure active color will be exported first. Could be important since some other software can discard other color attributes besides the first one

| Metadata | Value |
| --- | --- |
| `name` | "Prioritize Active Color" |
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

### `use_subsurf` — BOOLEAN

Export the last Catmull-Rom subdivision modifier as FBX subdivision (does not apply the modifier even if 'Apply Modifiers' is enabled)

| Metadata | Value |
| --- | --- |
| `name` | "Export Subdivision Surface" |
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

### `use_mesh_edges` — BOOLEAN

Export loose edges (as two-vertices polygons)

| Metadata | Value |
| --- | --- |
| `name` | "Loose Edges" |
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

### `use_tspace` — BOOLEAN

Add binormal and tangent vectors, together with normal they form the tangent space (will only work correctly with tris/quads only meshes!)

| Metadata | Value |
| --- | --- |
| `name` | "Tangent Space" |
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

### `use_triangles` — BOOLEAN

Convert all faces to triangles

| Metadata | Value |
| --- | --- |
| `name` | "Triangulate Faces" |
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

### `use_custom_props` — BOOLEAN

Export custom properties

| Metadata | Value |
| --- | --- |
| `name` | "Custom Properties" |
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

### `add_leaf_bones` — BOOLEAN

Append a final bone to the end of each chain to specify last bone length (use this when you intend to edit the armature from exported data)

| Metadata | Value |
| --- | --- |
| `name` | "Add Leaf Bones" |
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

### `primary_bone_axis` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Primary Bone Axis" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "Y" |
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
| `X` | X Axis | 0 |  |
| `Y` | Y Axis | 1 |  |
| `Z` | Z Axis | 2 |  |
| `-X` | -X Axis | 3 |  |
| `-Y` | -Y Axis | 4 |  |
| `-Z` | -Z Axis | 5 |  |

### `secondary_bone_axis` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Secondary Bone Axis" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "X" |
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
| `X` | X Axis | 0 |  |
| `Y` | Y Axis | 1 |  |
| `Z` | Z Axis | 2 |  |
| `-X` | -X Axis | 3 |  |
| `-Y` | -Y Axis | 4 |  |
| `-Z` | -Z Axis | 5 |  |

### `use_armature_deform_only` — BOOLEAN

Only write deforming bones (and non-deforming ones when they have deforming children)

| Metadata | Value |
| --- | --- |
| `name` | "Only Deform Bones" |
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

### `armature_nodetype` — ENUM

FBX type of node (object) used to represent Blender's armatures (use the Null type unless you experience issues with the other app, as other choices may not import back perfectly into Blender...)

| Metadata | Value |
| --- | --- |
| `name` | "Armature FBXNode Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NULL" |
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
| `NULL` | Null | 0 | 'Null' FBX node, similar to Blender's Empty (default) |
| `ROOT` | Root | 1 | 'Root' FBX node, supposed to be the root of chains of bones... |
| `LIMBNODE` | LimbNode | 2 | 'LimbNode' FBX node, a regular joint between two bones... |

### `bake_anim` — BOOLEAN

Export baked keyframe animation

| Metadata | Value |
| --- | --- |
| `name` | "Baked Animation" |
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

### `bake_anim_use_all_bones` — BOOLEAN

Force exporting at least one key of animation for all bones (needed with some target applications, like UE4)

| Metadata | Value |
| --- | --- |
| `name` | "Key All Bones" |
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

### `bake_anim_use_nla_strips` — BOOLEAN

Export each non-muted NLA strip as a separated FBX's AnimStack, if any, instead of global scene animation

| Metadata | Value |
| --- | --- |
| `name` | "NLA Strips" |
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

### `bake_anim_use_all_actions` — BOOLEAN

Export each action as a separated FBX's AnimStack, instead of global scene animation (note that animated objects will get all actions compatible with them, others will get no animation at all)

| Metadata | Value |
| --- | --- |
| `name` | "All Actions" |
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

### `bake_anim_force_startend_keying` — BOOLEAN

Always add a keyframe at start and end of actions for animated channels

| Metadata | Value |
| --- | --- |
| `name` | "Force Start/End Keying" |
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

### `bake_anim_step` — FLOAT

How often to evaluate animated values (in frames)

| Metadata | Value |
| --- | --- |
| `name` | "Sampling Rate" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 0.009999999776482582 |
| `hard_max` | 100.0 |
| `soft_min` | 0.10000000149011612 |
| `soft_max` | 10.0 |
| `step` | 3.0 |
| `precision` | 2 |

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

### `bake_anim_simplify_factor` — FLOAT

How much to simplify baked values (0.0 to disable, the higher the more simplified)

| Metadata | Value |
| --- | --- |
| `name` | "Simplify" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 0.0 |
| `hard_max` | 100.0 |
| `soft_min` | 0.0 |
| `soft_max` | 10.0 |
| `step` | 3.0 |
| `precision` | 2 |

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

### `path_mode` — ENUM

Method used to reference paths

| Metadata | Value |
| --- | --- |
| `name` | "Path Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "AUTO" |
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
| `AUTO` | Auto | 0 | Use relative paths with subdirectories only |
| `ABSOLUTE` | Absolute | 1 | Always write absolute paths |
| `RELATIVE` | Relative | 2 | Always write relative paths (where possible) |
| `MATCH` | Match | 3 | Match absolute/relative setting with input path |
| `STRIP` | Strip Path | 4 | Filename only |
| `COPY` | Copy | 5 | Copy the file to the destination path (or subdirectory) |

### `embed_textures` — BOOLEAN

Embed textures in FBX binary file (only for "Copy" path mode!)

| Metadata | Value |
| --- | --- |
| `name` | "Embed Textures" |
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

### `batch_mode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Batch Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "OFF" |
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
| `OFF` | Off | 0 | Active scene to file |
| `SCENE` | Scene | 1 | Each scene as a file |
| `COLLECTION` | Collection | 2 | Each collection (data-block ones) as a file, does not include content of children collections |
| `SCENE_COLLECTION` | Scene Collections | 3 | Each collection (including master, non-data-block ones) of each scene as a file, including content from children collections |
| `ACTIVE_SCENE_COLLECTION` | Active Scene Collections | 4 | Each collection (including master, non-data-block one) of the active scene as a file, including content from children collections |

### `use_batch_own_dir` — BOOLEAN

Create a dir for each exported file

| Metadata | Value |
| --- | --- |
| `name` | "Batch Own Dir" |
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

### `use_metadata` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Use Metadata" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | true |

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
  "is_animatable": false,
  "is_overridable": false,
  "is_array": false
}
```

### `axis_forward` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Forward" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "-Z" |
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
| `X` | X Forward | 0 |  |
| `Y` | Y Forward | 1 |  |
| `Z` | Z Forward | 2 |  |
| `-X` | -X Forward | 3 |  |
| `-Y` | -Y Forward | 4 |  |
| `-Z` | -Z Forward | 5 |  |

### `axis_up` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Up" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "Y" |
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
| `X` | X Up | 0 |  |
| `Y` | Y Up | 1 |  |
| `Z` | Z Up | 2 |  |
| `-X` | -X Up | 3 |  |
| `-Y` | -Y Up | 4 |  |
| `-Z` | -Z Up | 5 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.export_scene.html#bpy.ops.export_scene.fbx). Individual endpoint not verified.
- Installed declaration [addons_core/io_scene_fbx/__init__.py](../../Sources/scripts/addons_core/io_scene_fbx/__init__.py), class `ExportFBX`, line 290; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
