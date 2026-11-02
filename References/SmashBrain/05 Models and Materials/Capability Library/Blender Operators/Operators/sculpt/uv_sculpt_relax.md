---
title: "bpy.ops.sculpt.uv_sculpt_relax"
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

# bpy.ops.sculpt.uv_sculpt_relax

Related: [sculpt namespace](../../Namespaces/sculpt.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Relax UVs

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCULPT_OT_uv_sculpt_relax` |
| Display name | Relax UVs |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `use_invert` — BOOLEAN

Invert action for the duration of the stroke

| Metadata | Value |
| --- | --- |
| `name` | "Invert" |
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

### `relax_method` — ENUM

Algorithm used for UV relaxation

| Metadata | Value |
| --- | --- |
| `name` | "Relax Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "COTAN" |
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
| `LAPLACIAN` | Laplacian | 0 | Use Laplacian method for relaxation |
| `HC` | HC | 1 | Use HC method for relaxation |
| `COTAN` | Geometry | 2 | Use Geometry (cotangent) relaxation, making UVs follow the underlying 3D geometry |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.sculpt.html#bpy.ops.sculpt.uv_sculpt_relax). Individual endpoint not verified.
