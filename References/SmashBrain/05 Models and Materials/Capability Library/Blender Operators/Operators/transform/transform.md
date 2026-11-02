---
title: "bpy.ops.transform.transform"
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

# bpy.ops.transform.transform

Related: [transform namespace](../../Namespaces/transform.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Transform selected items by mode type

| Identity | Captured value |
| --- | --- |
| RNA identifier | `TRANSFORM_OT_transform` |
| Display name | Transform |
| RNA base | `OperatorProperties` |
| Keyword-property records | 32 |

## Parameters

### `mode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "TRANSLATION" |
| `default_validation` | "matches-static-enum-identifiers" |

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
  "is_animatable": true,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `INIT` | Init | -1 |  |
| `DUMMY` | Dummy | 0 |  |
| `TRANSLATION` | Translation | 1 |  |
| `ROTATION` | Rotation | 2 |  |
| `RESIZE` | Resize | 3 |  |
| `SKIN_RESIZE` | Skin Resize | 4 |  |
| `TOSPHERE` | To Sphere | 5 |  |
| `SHEAR` | Shear | 6 |  |
| `BEND` | Bend | 7 |  |
| `SHRINKFATTEN` | Shrink/Fatten | 8 |  |
| `TILT` | Tilt | 9 |  |
| `TRACKBALL` | Trackball | 10 |  |
| `PUSHPULL` | Push/Pull | 11 |  |
| `CREASE` | Crease | 12 |  |
| `VERTEX_CREASE` | Vertex Crease | 13 |  |
| `MIRROR` | Mirror | 14 |  |
| `BONE_SIZE` | Bone Size | 15 |  |
| `BONE_ENVELOPE` | Bone Envelope | 16 |  |
| `BONE_ENVELOPE_DIST` | Bone Envelope Distance | 33 |  |
| `CURVE_SHRINKFATTEN` | Curve Shrink/Fatten | 17 |  |
| `MASK_SHRINKFATTEN` | Mask Shrink/Fatten | 18 |  |
| `BONE_ROLL` | Bone Roll | 19 |  |
| `TIME_TRANSLATE` | Time Translate | 20 |  |
| `TIME_SLIDE` | Time Slide | 21 |  |
| `TIME_SCALE` | Time Scale | 22 |  |
| `TIME_EXTEND` | Time Extend | 23 |  |
| `BAKE_TIME` | Bake Time | 26 |  |
| `BWEIGHT` | Bevel Weight | 28 |  |
| `ALIGN` | Align | 29 |  |
| `EDGESLIDE` | Edge Slide | 30 |  |
| `SEQSLIDE` | Sequence Slide | 32 |  |
| `GPENCIL_OPACITY` | Grease Pencil Opacity | 35 |  |

### `value` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Values" |
| `subtype` | "XYZ" |
| `unit` | "NONE" |
| `default_array` | [0.0, 0.0, 0.0, 0.0] |
| `array_length` | 4 |
| `array_dimensions` | [4, 0, 0] |
| `hard_min` | -3.4028234663852886e+38 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | -3.4028234663852886e+38 |
| `soft_max` | 3.4028234663852886e+38 |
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
  "is_array": true
}
```

### `orient_axis` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Axis" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "Z" |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": false,
  "is_skip_save": true,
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
| `X` | X | 0 |  |
| `Y` | Y | 1 |  |
| `Z` | Z | 2 |  |

### `orient_type` — ENUM

Transformation orientation

**Unresolved enum default:** not-verifiable-from-empty-static-enum. The extracted value below is metadata, not a recommended executable argument.

| Metadata | Value |
| --- | --- |
| `name` | "Orientation" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "GLOBAL" |
| `default_validation` | "not-verifiable-from-empty-static-enum" |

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

No static enum items exposed. Do not interpret this as an empty set of legal runtime choices.

### `orient_matrix` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Matrix" |
| `subtype` | "MATRIX" |
| `unit` | "NONE" |
| `default_array` | [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0] |
| `array_length` | 9 |
| `array_dimensions` | [3, 3, 0] |
| `hard_min` | -3.4028234663852886e+38 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.0 |
| `soft_max` | 0.0 |
| `step` | 1.0 |
| `precision` | 3 |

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
  "is_array": true
}
```

### `orient_matrix_type` — ENUM

*No parameter description exposed.*

**Unresolved enum default:** not-verifiable-from-empty-static-enum. The extracted value below is metadata, not a recommended executable argument.

| Metadata | Value |
| --- | --- |
| `name` | "Matrix Orientation" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "GLOBAL" |
| `default_validation` | "not-verifiable-from-empty-static-enum" |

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
  "is_animatable": true,
  "is_overridable": false
}
```

No static enum items exposed. Do not interpret this as an empty set of legal runtime choices.

### `constraint_axis` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Constraint Axis" |
| `subtype` | "XYZ" |
| `unit` | "NONE" |
| `default_array` | [false, false, false] |
| `array_length` | 3 |
| `array_dimensions` | [3, 0, 0] |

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
  "is_array": true
}
```

### `mirror` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Mirror Editing" |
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

### `use_proportional_edit` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Proportional Editing" |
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

### `proportional_edit_falloff` — ENUM

Falloff type for proportional editing mode

| Metadata | Value |
| --- | --- |
| `name` | "Proportional Falloff" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SMOOTH" |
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
| `SMOOTH` | Smooth | 0 | Smooth falloff |
| `SPHERE` | Sphere | 1 | Spherical falloff |
| `ROOT` | Root | 2 | Root falloff |
| `INVERSE_SQUARE` | Inverse Square | 7 | Inverse Square falloff |
| `SHARP` | Sharp | 3 | Sharp falloff |
| `LINEAR` | Linear | 4 | Linear falloff |
| `CONSTANT` | Constant | 5 | Constant falloff |
| `RANDOM` | Random | 6 | Random falloff |

### `proportional_size` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Proportional Size" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 9.999999974752427e-07 |
| `hard_max` | 999999995904.0 |
| `soft_min` | 0.0010000000474974513 |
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

### `use_proportional_connected` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Connected" |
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

### `use_proportional_projected` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Projected (2D)" |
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

### `snap` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Use Snapping Options" |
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

### `snap_elements` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Snap to Elements" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_flag` | ["INCREMENT"] |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": true,
  "is_hidden": true,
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
| `INCREMENT` | Increment | 256 | Snap to increments |
| `GRID` | Grid | 128 | Snap to grid |
| `VERTEX` | Vertex | 5 | Snap to vertices |
| `EDGE` | Edge | 16 | Snap to edges |
| `FACE` | Face | 32 | Snap by projecting onto faces |
| `VOLUME` | Volume | 64 | Snap to volume |
| `EDGE_MIDPOINT` | Edge Center | 2 | Snap to the middle of edges |
| `EDGE_PERPENDICULAR` | Edge Perpendicular | 8 | Snap to the nearest point on an edge |
| `FACE_PROJECT` | Face Project | 1024 | Snap by projecting onto faces |
| `FACE_NEAREST` | Face Nearest | 512 | Snap to nearest point on faces |

### `use_snap_project` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Project Individual Elements" |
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

### `snap_target` — ENUM

Point on source that will snap to target

| Metadata | Value |
| --- | --- |
| `name` | "Snap Base" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "CLOSEST" |
| `default_validation` | "matches-static-enum-identifiers" |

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
  "is_animatable": true,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `CLOSEST` | Closest | 0 | Snap closest point onto target |
| `CENTER` | Center | 1 | Snap transformation center onto target |
| `MEDIAN` | Median | 2 | Snap median onto target |
| `ACTIVE` | Active | 3 | Snap active onto target |

### `use_snap_self` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Target: Include Active" |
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
  "is_animatable": true,
  "is_overridable": false,
  "is_array": false
}
```

### `use_snap_edit` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Target: Include Edit" |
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
  "is_animatable": true,
  "is_overridable": false,
  "is_array": false
}
```

### `use_snap_nonedit` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Target: Include Non-Edited" |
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
  "is_animatable": true,
  "is_overridable": false,
  "is_array": false
}
```

### `use_snap_selectable` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Target: Exclude Non-Selectable" |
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

### `snap_point` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Point" |
| `subtype` | "XYZ" |
| `unit` | "NONE" |
| `default_array` | [0.0, 0.0, 0.0] |
| `array_length` | 3 |
| `array_dimensions` | [3, 0, 0] |
| `hard_min` | -3.4028234663852886e+38 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | -3.4028234663852886e+38 |
| `soft_max` | 3.4028234663852886e+38 |
| `step` | 1.0 |
| `precision` | 3 |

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
  "is_animatable": true,
  "is_overridable": false,
  "is_array": true
}
```

### `snap_align` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Align with Point Normal" |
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

### `snap_normal` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Normal" |
| `subtype` | "XYZ" |
| `unit` | "NONE" |
| `default_array` | [0.0, 0.0, 0.0] |
| `array_length` | 3 |
| `array_dimensions` | [3, 0, 0] |
| `hard_min` | -3.4028234663852886e+38 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | -3.4028234663852886e+38 |
| `soft_max` | 3.4028234663852886e+38 |
| `step` | 1.0 |
| `precision` | 3 |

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
  "is_animatable": true,
  "is_overridable": false,
  "is_array": true
}
```

### `gpencil_strokes` — BOOLEAN

Edit selected Grease Pencil strokes

| Metadata | Value |
| --- | --- |
| `name` | "Edit Grease Pencil" |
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

### `texture_space` — BOOLEAN

Edit object data texture space

| Metadata | Value |
| --- | --- |
| `name` | "Edit Texture Space" |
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

### `remove_on_cancel` — BOOLEAN

Remove elements on cancel

| Metadata | Value |
| --- | --- |
| `name` | "Remove on Cancel" |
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

### `use_duplicated_keyframes` — BOOLEAN

Transform duplicated keyframes

| Metadata | Value |
| --- | --- |
| `name` | "Duplicated Keyframes" |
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

### `center_override` — FLOAT

Force using this center value (when set)

| Metadata | Value |
| --- | --- |
| `name` | "Center Override" |
| `subtype` | "XYZ" |
| `unit` | "NONE" |
| `default_array` | [0.0, 0.0, 0.0] |
| `array_length` | 3 |
| `array_dimensions` | [3, 0, 0] |
| `hard_min` | -3.4028234663852886e+38 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | -10000.0 |
| `soft_max` | 10000.0 |
| `step` | 10.0 |
| `precision` | 3 |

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
  "is_array": true
}
```

### `release_confirm` — BOOLEAN

Always confirm operation when releasing button

| Metadata | Value |
| --- | --- |
| `name` | "Confirm on Release" |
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

### `use_accurate` — BOOLEAN

Use accurate transformation

| Metadata | Value |
| --- | --- |
| `name` | "Accurate" |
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

### `use_automerge_and_split` — BOOLEAN

Forces the use of Auto Merge and Split

| Metadata | Value |
| --- | --- |
| `name` | "Auto Merge & Split" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.transform.html#bpy.ops.transform.transform). Individual endpoint not verified.
