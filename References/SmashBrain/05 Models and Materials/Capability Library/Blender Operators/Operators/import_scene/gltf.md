---
title: "bpy.ops.import_scene.gltf"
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

# bpy.ops.import_scene.gltf

Related: [import_scene namespace](../../Namespaces/import_scene.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Load a glTF 2.0 file

| Identity | Captured value |
| --- | --- |
| RNA identifier | `IMPORT_SCENE_OT_gltf` |
| Display name | Import glTF 2.0 |
| RNA base | `OperatorProperties` |
| Keyword-property records | 15 |

## Parameters

### `filepath` — STRING

Filepath used for importing the file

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

### `export_import_convert_lighting_mode` — ENUM

Optional backwards compatibility for non-standard render engines. Applies to lights

| Metadata | Value |
| --- | --- |
| `name` | "Lighting Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SPEC" |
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
| `SPEC` | Standard | 0 | Physically-based glTF lighting units (cd, lx, nt) |
| `COMPAT` | Unitless | 1 | Non-physical, unitless lighting. Useful when exposure controls are not available |
| `RAW` | Raw (Deprecated) | 2 | Blender lighting strengths with no conversion |

### `filter_glob` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "filter_glob" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "*.glb;*.gltf" |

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

### `files` — COLLECTION

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "File Path" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `fixed_type` | "OperatorFileListElement" |

Property flags (not operator registration options):

```json
{
  "is_readonly": true,
  "is_required": false,
  "is_enum_flag": false,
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

### `loglevel` — INT

Log Level

| Metadata | Value |
| --- | --- |
| `name` | "Log Level" |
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

### `import_pack_images` — BOOLEAN

Pack all images into .blend file

| Metadata | Value |
| --- | --- |
| `name` | "Pack Images" |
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

### `merge_vertices` — BOOLEAN

The glTF format requires discontinuous normals, UVs, and other vertex attributes to be stored as separate vertices, as required for rendering on typical graphics hardware. This option attempts to combine co-located vertices where possible. Currently cannot combine verts with different normals

| Metadata | Value |
| --- | --- |
| `name` | "Merge Vertices" |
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

### `import_shading` — ENUM

How normals are computed during import

| Metadata | Value |
| --- | --- |
| `name` | "Shading" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NORMALS" |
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
| `NORMALS` | Use Normal Data | 0 |  |
| `FLAT` | Flat Shading | 1 |  |
| `SMOOTH` | Smooth Shading | 2 |  |

### `bone_heuristic` — ENUM

Heuristic for placing bones. Tries to make bones pretty

| Metadata | Value |
| --- | --- |
| `name` | "Bone Dir" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "BLENDER" |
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
| `BLENDER` | Blender (best for import/export round trip) | 0 | Good for re-importing glTFs exported from Blender, and re-exporting glTFs to glTFs after Blender editing. Bone tips are placed on their local +Y axis (in glTF space) |
| `TEMPERANCE` | Temperance (average) | 1 | Decent all-around strategy. A bone with one child has its tip placed on the local axis closest to its child |
| `FORTUNE` | Fortune (may look better, less accurate) | 2 | Might look better than Temperance, but also might have errors. A bone with one child has its tip placed at its child's root. Non-uniform scalings may get messed up though, so beware |

### `disable_bone_shape` — BOOLEAN

Do not create bone shapes

| Metadata | Value |
| --- | --- |
| `name` | "Disable Bone Shape" |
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

### `bone_shape_scale_factor` — FLOAT

Scale factor for bone shapes

| Metadata | Value |
| --- | --- |
| `name` | "Bone Shape Scale" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | -3.4028234663852886e+38 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | -3.4028234663852886e+38 |
| `soft_max` | 3.4028234663852886e+38 |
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

### `guess_original_bind_pose` — BOOLEAN

Try to guess the original bind pose for skinned meshes from the inverse bind matrices. When off, use default/rest pose as bind pose

| Metadata | Value |
| --- | --- |
| `name` | "Guess Original Bind Pose" |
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

### `import_webp_texture` — BOOLEAN

If a texture exists in WebP format, loads the WebP texture instead of the fallback PNG/JPEG one

| Metadata | Value |
| --- | --- |
| `name` | "Import WebP Textures" |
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

### `import_select_created_objects` — BOOLEAN

Select created objects at the end of the import

| Metadata | Value |
| --- | --- |
| `name` | "Select Imported Objects" |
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

### `import_scene_extras` — BOOLEAN

Import scene extras as custom properties. Existing custom properties will be overwritten

| Metadata | Value |
| --- | --- |
| `name` | "Import Scene Extras" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.import_scene.html#bpy.ops.import_scene.gltf). Individual endpoint not verified.
- Installed declaration [addons_core/io_scene_gltf2/__init__.py](../../Sources/scripts/addons_core/io_scene_gltf2/__init__.py), class `ImportGLTF2`, line 1817; source notice Apache-2.0. Declaration matched syntactically, not behaviorally reviewed.
