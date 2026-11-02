---
title: "bpy.ops.image.convert_to_mesh_plane"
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

# bpy.ops.image.convert_to_mesh_plane

Related: [image namespace](../../Namespaces/image.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Convert selected reference images to textured mesh plane

| Identity | Captured value |
| --- | --- |
| RNA identifier | `IMAGE_OT_convert_to_mesh_plane` |
| Display name | Convert Image Empty to Mesh Plane |
| RNA base | `OperatorProperties` |
| Keyword-property records | 14 |

## Parameters

### `interpolation` — ENUM

Texture interpolation

| Metadata | Value |
| --- | --- |
| `name` | "Interpolation" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "Linear" |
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
| `Linear` | Linear | 0 | Linear interpolation |
| `Closest` | Closest | 1 | No interpolation (sample closest texel) |
| `Cubic` | Cubic | 2 | Cubic interpolation |
| `Smart` | Smart | 3 | Bicubic when magnifying, else bilinear (OSL only) |

### `extension` — ENUM

How the image is extrapolated past its original bounds

| Metadata | Value |
| --- | --- |
| `name` | "Extension" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "CLIP" |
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
| `CLIP` | Clip | 0 | Clip to image size and set exterior pixels as transparent |
| `EXTEND` | Extend | 1 | Extend by repeating edge pixels of the image |
| `REPEAT` | Repeat | 2 | Cause the image to repeat horizontally and vertically |

### `alpha_mode` — ENUM

Representation of alpha in the image file, to convert to and from when saving and loading the image

| Metadata | Value |
| --- | --- |
| `name` | "Alpha Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "STRAIGHT" |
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
| `STRAIGHT` | Straight | 0 | Store RGB and alpha channels separately with alpha acting as a mask, also known as unassociated alpha. Commonly used by image editing applications and file formats like PNG. |
| `PREMUL` | Premultiplied | 1 | Store RGB channels with alpha multiplied in, also known as associated alpha. The natural format for renders and used by file formats like OpenEXR. |
| `CHANNEL_PACKED` | Channel Packed | 2 | Different images are packed in the RGB and alpha channels, and they should not affect each other. Channel packing is commonly used by game engines to save memory. |
| `NONE` | None | 3 | Ignore alpha channel from the file and make image fully opaque |

### `use_auto_refresh` — BOOLEAN

Always refresh image on frame changes

| Metadata | Value |
| --- | --- |
| `name` | "Auto Refresh" |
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

### `relative` — BOOLEAN

Use relative file paths

| Metadata | Value |
| --- | --- |
| `name` | "Relative Paths" |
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

### `shader` — ENUM

Node shader to use

| Metadata | Value |
| --- | --- |
| `name` | "Shader" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "PRINCIPLED" |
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
| `PRINCIPLED` | Principled | 0 | Principled shader |
| `SHADELESS` | Shadeless | 1 | Only visible to camera and reflections |
| `EMISSION` | Emission | 2 | Emission shader |

### `emit_strength` — FLOAT

Strength of emission

| Metadata | Value |
| --- | --- |
| `name` | "Emission Strength" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 0.0 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.0 |
| `soft_max` | 10.0 |
| `step` | 100.0 |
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

### `use_transparency` — BOOLEAN

Use alpha channel for transparency

| Metadata | Value |
| --- | --- |
| `name` | "Use Alpha" |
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

### `render_method` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Render Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "DITHERED" |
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
| `DITHERED` | Dithered | 0 | Allows for grayscale hashed transparency, and compatible with render passes and ray-tracing. Also known as deferred rendering. |
| `BLENDED` | Blended | 1 | Allows for colored transparency, but incompatible with render passes and ray-tracing. Also known as forward rendering. |

### `use_backface_culling` — BOOLEAN

Use backface culling to hide the back side of faces

| Metadata | Value |
| --- | --- |
| `name` | "Backface Culling" |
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

### `show_transparent_back` — BOOLEAN

Render multiple transparent layers (may introduce transparency sorting problems)

| Metadata | Value |
| --- | --- |
| `name` | "Show Backface" |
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

### `overwrite_material` — BOOLEAN

Overwrite existing material with the same name

| Metadata | Value |
| --- | --- |
| `name` | "Overwrite Material" |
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

### `name_from` — ENUM

Name for new mesh object and material

| Metadata | Value |
| --- | --- |
| `name` | "Name After" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "OBJECT" |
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
| `OBJECT` | Source Object | 0 | Name after object source with a suffix |
| `IMAGE` | Source Image | 1 | Name from loaded image |

### `delete_ref` — BOOLEAN

Delete empty image object once mesh plane is created

| Metadata | Value |
| --- | --- |
| `name` | "Delete Reference Object" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.image.html#bpy.ops.image.convert_to_mesh_plane). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/image_as_planes.py](../../Sources/scripts/startup/bl_operators/image_as_planes.py), class `IMAGE_OT_convert_to_mesh_plane`, line 1089; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
