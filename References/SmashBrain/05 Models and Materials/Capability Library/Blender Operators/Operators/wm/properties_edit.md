---
title: "bpy.ops.wm.properties_edit"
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

# bpy.ops.wm.properties_edit

Related: [wm namespace](../../Namespaces/wm.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Change a custom property's type, or adjust how it is displayed in the interface

| Identity | Captured value |
| --- | --- |
| RNA identifier | `WM_OT_properties_edit` |
| Display name | Edit Property |
| RNA base | `OperatorProperties` |
| Keyword-property records | 25 |

## Parameters

### `data_path` — STRING

Property data_path edit

| Metadata | Value |
| --- | --- |
| `name` | "Property Edit" |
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

### `property_name` — STRING

Property name edit

| Metadata | Value |
| --- | --- |
| `name` | "Property Name" |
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

### `property_type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "FLOAT" |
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
| `FLOAT` | Float | 0 | A single floating-point value |
| `FLOAT_ARRAY` | Float Array | 1 | An array of floating-point values |
| `INT` | Integer | 2 | A single integer |
| `INT_ARRAY` | Integer Array | 3 | An array of integers |
| `BOOL` | Boolean | 4 | A true or false value |
| `BOOL_ARRAY` | Boolean Array | 5 | An array of true or false values |
| `STRING` | String | 6 | A string value |
| `DATA_BLOCK` | Data-Block | 7 | A data-block value |
| `PYTHON` | Python | 8 | Edit a Python value directly, for unsupported property types |

### `is_overridable_library` — BOOLEAN

Allow the property to be overridden when the data-block is linked

| Metadata | Value |
| --- | --- |
| `name` | "Library Overridable" |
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

### `description` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Description" |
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

### `use_soft_limits` — BOOLEAN

Limits the Property Value slider to a range, values outside the range must be inputted numerically

| Metadata | Value |
| --- | --- |
| `name` | "Soft Limits" |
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

### `array_length` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Array Length" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 3 |
| `hard_min` | 1 |
| `hard_max` | 32 |
| `soft_min` | 1 |
| `soft_max` | 32 |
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

### `default_int` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Default Value" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_array` | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] |
| `array_length` | 32 |
| `array_dimensions` | [32, 0, 0] |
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
  "is_array": true
}
```

### `min_int` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Min" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | -10000 |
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

### `max_int` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Max" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 10000 |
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

### `soft_min_int` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Soft Min" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | -10000 |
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

### `soft_max_int` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Soft Max" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 10000 |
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

### `step_int` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Step" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 1 |
| `hard_max` | 2147483647 |
| `soft_min` | 1 |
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

### `default_bool` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Default Value" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_array` | [false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false] |
| `array_length` | 32 |
| `array_dimensions` | [32, 0, 0] |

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

### `default_float` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Default Value" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_array` | [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0] |
| `array_length` | 32 |
| `array_dimensions` | [32, 0, 0] |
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
  "is_array": true
}
```

### `min_float` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Min" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | -10000.0 |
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

### `max_float` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Max" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | -10000.0 |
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

### `soft_min_float` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Soft Min" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | -10000.0 |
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

### `soft_max_float` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Soft Max" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | -10000.0 |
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

### `precision` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Precision" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 3 |
| `hard_min` | 0 |
| `hard_max` | 8 |
| `soft_min` | 0 |
| `soft_max` | 8 |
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

### `step_float` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Step" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.10000000149011612 |
| `hard_min` | 0.0010000000474974513 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.0010000000474974513 |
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

### `subtype` — ENUM

*No parameter description exposed.*

**Unresolved enum default:** not-verifiable-from-empty-static-enum. The extracted value below is metadata, not a recommended executable argument.

| Metadata | Value |
| --- | --- |
| `name` | "Subtype" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "" |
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

### `default_string` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Default Value" |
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

### `id_type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "ID Type" |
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
| `ACTION` | Action | 17217 |  |
| `ARMATURE` | Armature | 21057 |  |
| `BRUSH` | Brush | 21058 |  |
| `CACHEFILE` | Cache File | 17987 |  |
| `CAMERA` | Camera | 16707 |  |
| `COLLECTION` | Collection | 21063 |  |
| `CURVE` | Curve | 21827 |  |
| `CURVES` | Curves | 22083 |  |
| `FONT` | Font | 18006 |  |
| `GREASEPENCIL` | Grease Pencil | 17479 |  |
| `GREASEPENCIL_V3` | Grease Pencil v3 | 20551 |  |
| `IMAGE` | Image | 19785 |  |
| `KEY` | Key | 17739 |  |
| `LATTICE` | Lattice | 21580 |  |
| `LIBRARY` | Library | 18764 |  |
| `LIGHT` | Light | 16716 |  |
| `LIGHT_PROBE` | Light Probe | 20556 |  |
| `LINESTYLE` | Line Style | 21324 |  |
| `MASK` | Mask | 21325 |  |
| `MATERIAL` | Material | 16717 |  |
| `MESH` | Mesh | 17741 |  |
| `META` | Metaball | 16973 |  |
| `MOVIECLIP` | Movie Clip | 17229 |  |
| `NODETREE` | Node Tree | 21582 |  |
| `OBJECT` | Object | 16975 |  |
| `PAINTCURVE` | Paint Curve | 17232 |  |
| `PALETTE` | Palette | 19536 |  |
| `PARTICLE` | Particle | 16720 |  |
| `POINTCLOUD` | Point Cloud | 21584 |  |
| `SCENE` | Scene | 17235 |  |
| `SCREEN` | Screen | 21075 |  |
| `SOUND` | Sound | 20307 |  |
| `SPEAKER` | Speaker | 19283 |  |
| `TEXT` | Text | 22612 |  |
| `TEXTURE` | Texture | 17748 |  |
| `VOLUME` | Volume | 20310 |  |
| `WINDOWMANAGER` | Window Manager | 19799 |  |
| `WORKSPACE` | Workspace | 21335 |  |
| `WORLD` | World | 20311 |  |

### `eval_string` — STRING

Python value for unsupported custom property types

| Metadata | Value |
| --- | --- |
| `name` | "Value" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.wm.html#bpy.ops.wm.properties_edit). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/wm.py](../../Sources/scripts/startup/bl_operators/wm.py), class `WM_OT_properties_edit`, line 1429; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
