---
title: "bpy.ops.uv.export_layout"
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

# bpy.ops.uv.export_layout

Related: [uv namespace](../../Namespaces/uv.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Export UV layout to file

| Identity | Captured value |
| --- | --- |
| RNA identifier | `UV_OT_export_layout` |
| Display name | Export UV Layout |
| RNA base | `OperatorProperties` |
| Keyword-property records | 8 |

## Parameters

### `filepath` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "filepath" |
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

### `export_all` — BOOLEAN

Export all UVs in this mesh (not just visible ones)

| Metadata | Value |
| --- | --- |
| `name` | "All UVs" |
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

### `export_tiles` — ENUM

Choose whether to export only the [0, 1] range, or all UV tiles

| Metadata | Value |
| --- | --- |
| `name` | "Export Tiles" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NONE" |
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
| `NONE` | None | 0 | Export only UVs in the [0, 1] range |
| `UDIM` | UDIM | 1 | Export tiles in the UDIM numbering scheme: 1001 + u_tile + 10*v_tile |
| `UV` | UVTILE | 2 | Export tiles in the UVTILE numbering scheme: u(u_tile + 1)_v(v_tile + 1) |

### `modified` — BOOLEAN

Exports UVs from the modified mesh

| Metadata | Value |
| --- | --- |
| `name` | "Modified" |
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

### `mode` — ENUM

File format to export the UV layout to

| Metadata | Value |
| --- | --- |
| `name` | "Format" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "PNG" |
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
| `SVG` | Scalable Vector Graphic (.svg) | 0 | Export the UV layout to a vector SVG file |
| `EPS` | Encapsulated PostScript (.eps) | 1 | Export the UV layout to a vector EPS file |
| `PNG` | PNG Image (.png) | 2 | Export the UV layout to a bitmap image |

### `size` — INT

Dimensions of the exported file

| Metadata | Value |
| --- | --- |
| `name` | "Size" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_array` | [1024, 1024] |
| `array_length` | 2 |
| `array_dimensions` | [2, 0, 0] |
| `hard_min` | 8 |
| `hard_max` | 32768 |
| `soft_min` | 8 |
| `soft_max` | 32768 |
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

### `opacity` — FLOAT

Set amount of opacity for exported UV layout

| Metadata | Value |
| --- | --- |
| `name` | "Fill Opacity" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.25 |
| `hard_min` | 0.0 |
| `hard_max` | 1.0 |
| `soft_min` | 0.0 |
| `soft_max` | 1.0 |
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

### `check_existing` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "check_existing" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.uv.html#bpy.ops.uv.export_layout). Individual endpoint not verified.
- Installed declaration [addons_core/io_mesh_uv_layout/__init__.py](../../Sources/scripts/addons_core/io_mesh_uv_layout/__init__.py), class `ExportUVLayout`, line 44; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
