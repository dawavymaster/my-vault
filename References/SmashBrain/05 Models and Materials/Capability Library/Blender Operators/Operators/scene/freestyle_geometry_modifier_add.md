---
title: "bpy.ops.scene.freestyle_geometry_modifier_add"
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

# bpy.ops.scene.freestyle_geometry_modifier_add

Related: [scene namespace](../../Namespaces/scene.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add a stroke geometry modifier to the line style associated with the active lineset

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCENE_OT_freestyle_geometry_modifier_add` |
| Display name | Add Stroke Geometry Modifier |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "2D_OFFSET" |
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
| `2D_OFFSET` | 2D Offset | 17 |  |
| `2D_TRANSFORM` | 2D Transform | 18 |  |
| `BACKBONE_STRETCHER` | Backbone Stretcher | 11 |  |
| `BEZIER_CURVE` | Bézier Curve | 6 |  |
| `BLUEPRINT` | Blueprint | 16 |  |
| `GUIDING_LINES` | Guiding Lines | 15 |  |
| `PERLIN_NOISE_1D` | Perlin Noise 1D | 9 |  |
| `PERLIN_NOISE_2D` | Perlin Noise 2D | 10 |  |
| `POLYGONIZATION` | Polygonization | 14 |  |
| `SAMPLING` | Sampling | 5 |  |
| `SIMPLIFICATION` | Simplification | 22 |  |
| `SINUS_DISPLACEMENT` | Sinus Displacement | 7 |  |
| `SPATIAL_NOISE` | Spatial Noise | 8 |  |
| `TIP_REMOVER` | Tip Remover | 12 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.scene.html#bpy.ops.scene.freestyle_geometry_modifier_add). Individual endpoint not verified.
