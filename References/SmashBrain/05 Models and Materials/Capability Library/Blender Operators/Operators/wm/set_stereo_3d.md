---
title: "bpy.ops.wm.set_stereo_3d"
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

# bpy.ops.wm.set_stereo_3d

Related: [wm namespace](../../Namespaces/wm.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Toggle 3D stereo support for current window (or change the display mode)

| Identity | Captured value |
| --- | --- |
| RNA identifier | `WM_OT_set_stereo_3d` |
| Display name | Set Stereo 3D |
| RNA base | `OperatorProperties` |
| Keyword-property records | 5 |

## Parameters

### `display_mode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Display Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ANAGLYPH" |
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
| `ANAGLYPH` | Anaglyph | 0 | Render views for left and right eyes as two differently filtered colors in a single image (anaglyph glasses are required) |
| `INTERLACE` | Interlace | 1 | Render views for left and right eyes interlaced in a single image (3D-ready monitor is required) |
| `TIMESEQUENTIAL` | Time Sequential | 2 | Render alternate eyes (also known as page flip, quad buffer support in the graphic card is required) |
| `SIDEBYSIDE` | Side-by-Side | 3 | Render views for left and right eyes side-by-side |
| `TOPBOTTOM` | Top-Bottom | 4 | Render views for left and right eyes one above another |

### `anaglyph_type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Anaglyph Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "RED_CYAN" |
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
| `RED_CYAN` | Red-Cyan | 0 |  |
| `GREEN_MAGENTA` | Green-Magenta | 1 |  |
| `YELLOW_BLUE` | Yellow-Blue | 2 |  |

### `interlace_type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Interlace Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ROW_INTERLEAVED" |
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
| `ROW_INTERLEAVED` | Row Interleaved | 0 |  |
| `COLUMN_INTERLEAVED` | Column Interleaved | 1 |  |
| `CHECKERBOARD_INTERLEAVED` | Checkerboard Interleaved | 2 |  |

### `use_interlace_swap` — BOOLEAN

Swap left and right stereo channels

| Metadata | Value |
| --- | --- |
| `name` | "Swap Left/Right" |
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

### `use_sidebyside_crosseyed` — BOOLEAN

Right eye should see left image and vice versa

| Metadata | Value |
| --- | --- |
| `name` | "Cross-Eyed" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.wm.html#bpy.ops.wm.set_stereo_3d). Individual endpoint not verified.
