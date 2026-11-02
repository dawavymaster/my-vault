---
title: "bpy.ops.object.data_instance_add"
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

# bpy.ops.object.data_instance_add

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add an object data instance

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_data_instance_add` |
| Display name | Add Object Data Instance |
| RNA base | `OperatorProperties` |
| Keyword-property records | 9 |

## Parameters

### `name` — STRING

Name of the data-block to use by the operator

| Metadata | Value |
| --- | --- |
| `name` | "Name" |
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
  "is_skip_save": true,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": true,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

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

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ACTION" |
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

### `align` — ENUM

The alignment of the new object

| Metadata | Value |
| --- | --- |
| `name` | "Align" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "WORLD" |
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
| `WORLD` | World | 0 | Align the new object to the world |
| `VIEW` | View | 1 | Align the new object to the view |
| `CURSOR` | 3D Cursor | 2 | Use the 3D cursor orientation for the new object |

### `location` — FLOAT

Location for the newly added object

| Metadata | Value |
| --- | --- |
| `name` | "Location" |
| `subtype` | "XYZ_LENGTH" |
| `unit` | "LENGTH" |
| `default_array` | [0.0, 0.0, 0.0] |
| `array_length` | 3 |
| `array_dimensions` | [3, 0, 0] |
| `hard_min` | -999999995904.0 |
| `hard_max` | 999999995904.0 |
| `soft_min` | -1000.0 |
| `soft_max` | 1000.0 |
| `step` | 1.0 |
| `precision` | 3 |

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
  "is_overridable": false,
  "is_array": true
}
```

### `rotation` — FLOAT

Rotation for the newly added object

| Metadata | Value |
| --- | --- |
| `name` | "Rotation" |
| `subtype` | "EULER" |
| `unit` | "ROTATION" |
| `default_array` | [0.0, 0.0, 0.0] |
| `array_length` | 3 |
| `array_dimensions` | [3, 0, 0] |
| `hard_min` | -999999995904.0 |
| `hard_max` | 999999995904.0 |
| `soft_min` | -6.2831854820251465 |
| `soft_max` | 6.2831854820251465 |
| `step` | 10.0 |
| `precision` | 3 |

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
  "is_overridable": false,
  "is_array": true
}
```

### `scale` — FLOAT

Scale for the newly added object

| Metadata | Value |
| --- | --- |
| `name` | "Scale" |
| `subtype` | "XYZ_LENGTH" |
| `unit` | "LENGTH" |
| `default_array` | [0.0, 0.0, 0.0] |
| `array_length` | 3 |
| `array_dimensions` | [3, 0, 0] |
| `hard_min` | -999999995904.0 |
| `hard_max` | 999999995904.0 |
| `soft_min` | -1000.0 |
| `soft_max` | 1000.0 |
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

### `drop_x` — INT

X-coordinate (screen space) to place the new object under

| Metadata | Value |
| --- | --- |
| `name` | "Drop X" |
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

### `drop_y` — INT

Y-coordinate (screen space) to place the new object under

| Metadata | Value |
| --- | --- |
| `name` | "Drop Y" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.data_instance_add). Individual endpoint not verified.
