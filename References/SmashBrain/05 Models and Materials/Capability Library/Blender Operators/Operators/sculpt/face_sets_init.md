---
title: "bpy.ops.sculpt.face_sets_init"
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

# bpy.ops.sculpt.face_sets_init

Related: [sculpt namespace](../../Namespaces/sculpt.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Initializes all Face Sets in the mesh

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCULPT_OT_face_sets_init` |
| Display name | Init Face Sets |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `mode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "LOOSE_PARTS" |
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
| `LOOSE_PARTS` | Face Sets from Loose Parts | 0 | Create a Face Set per loose part in the mesh |
| `MATERIALS` | Face Sets from Material Slots | 1 | Create a Face Set per Material Slot |
| `NORMALS` | Face Sets from Mesh Normals | 2 | Create Face Sets for Faces that have similar normal |
| `UV_SEAMS` | Face Sets from UV Seams | 3 | Create Face Sets using UV Seams as boundaries |
| `CREASES` | Face Sets from Edge Creases | 4 | Create Face Sets using Edge Creases as boundaries |
| `BEVEL_WEIGHT` | Face Sets from Bevel Weight | 6 | Create Face Sets using Bevel Weights as boundaries |
| `SHARP_EDGES` | Face Sets from Sharp Edges | 5 | Create Face Sets using Sharp Edges as boundaries |
| `FACE_SET_BOUNDARIES` | Face Sets from Face Set Boundaries | 8 | Create a Face Set per isolated Face Set |

### `threshold` — FLOAT

Minimum value to consider a certain attribute a boundary when creating the Face Sets

| Metadata | Value |
| --- | --- |
| `name` | "Threshold" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.5 |
| `hard_min` | 0.0 |
| `hard_max` | 1.0 |
| `soft_min` | 0.0 |
| `soft_max` | 1.0 |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.sculpt.html#bpy.ops.sculpt.face_sets_init). Individual endpoint not verified.
