---
title: "bpy.ops.object.mode_set_with_submode"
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

# bpy.ops.object.mode_set_with_submode

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Sets the object interaction mode

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_mode_set_with_submode` |
| Display name | Set Object Mode with Sub-mode |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `mode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Mode" |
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
| `OBJECT` | Object Mode | 0 |  |
| `EDIT` | Edit Mode | 1 |  |
| `POSE` | Pose Mode | 64 |  |
| `SCULPT` | Sculpt Mode | 2 |  |
| `VERTEX_PAINT` | Vertex Paint | 4 |  |
| `WEIGHT_PAINT` | Weight Paint | 8 |  |
| `TEXTURE_PAINT` | Texture Paint | 16 |  |
| `PARTICLE_EDIT` | Particle Edit | 32 |  |
| `EDIT_GPENCIL` | Edit Mode | 128 | Edit Grease Pencil Strokes |
| `SCULPT_GREASE_PENCIL` | Sculpt Mode | 512 | Sculpt Grease Pencil Strokes |
| `PAINT_GREASE_PENCIL` | Draw Mode | 256 | Paint Grease Pencil Strokes |
| `WEIGHT_GREASE_PENCIL` | Weight Paint | 1024 | Grease Pencil Weight Paint Strokes |
| `VERTEX_GREASE_PENCIL` | Vertex Paint | 2048 | Grease Pencil Vertex Paint Strokes |
| `SCULPT_CURVES` | Sculpt Mode | 4096 |  |

### `toggle` — BOOLEAN

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Toggle" |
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

### `mesh_select_mode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Mesh Mode" |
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
  "is_hidden": true,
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
| `VERT` | Vertex | 1 | Vertex selection mode |
| `EDGE` | Edge | 2 | Edge selection mode |
| `FACE` | Face | 4 | Face selection mode |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.mode_set_with_submode). Individual endpoint not verified.
