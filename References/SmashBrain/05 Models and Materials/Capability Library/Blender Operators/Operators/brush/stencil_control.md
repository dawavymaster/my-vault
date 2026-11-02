---
title: "bpy.ops.brush.stencil_control"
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

# bpy.ops.brush.stencil_control

Related: [brush namespace](../../Namespaces/brush.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Control the stencil brush

| Identity | Captured value |
| --- | --- |
| RNA identifier | `BRUSH_OT_stencil_control` |
| Display name | Stencil Brush Control |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `mode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Tool" |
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
| `TRANSLATION` | Translation | 0 |  |
| `SCALE` | Scale | 1 |  |
| `ROTATION` | Rotation | 2 |  |

### `texmode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Tool" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "PRIMARY" |
| `default_validation` | "matches-static-enum-identifiers" |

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
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `PRIMARY` | Primary | 0 |  |
| `SECONDARY` | Secondary | 1 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.brush.html#bpy.ops.brush.stencil_control). Individual endpoint not verified.
