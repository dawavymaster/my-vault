---
title: "bpy.ops.mesh.quads_convert_to_tris"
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

# bpy.ops.mesh.quads_convert_to_tris

Related: [mesh namespace](../../Namespaces/mesh.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Triangulate selected faces

| Identity | Captured value |
| --- | --- |
| RNA identifier | `MESH_OT_quads_convert_to_tris` |
| Display name | Triangulate Faces |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `quad_method` — ENUM

Method for splitting the quads into triangles

| Metadata | Value |
| --- | --- |
| `name` | "Quad Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "BEAUTY" |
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
| `BEAUTY` | Beauty | 0 | Split the quads in nice triangles, slower method |
| `FIXED` | Fixed | 1 | Split the quads on the first and third vertices |
| `FIXED_ALTERNATE` | Fixed Alternate | 2 | Split the quads on the 2nd and 4th vertices |
| `SHORTEST_DIAGONAL` | Shortest Diagonal | 3 | Split the quads along their shortest diagonal |
| `LONGEST_DIAGONAL` | Longest Diagonal | 4 | Split the quads along their longest diagonal |

### `ngon_method` — ENUM

Method for splitting the n-gons into triangles

| Metadata | Value |
| --- | --- |
| `name` | "N-gon Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "BEAUTY" |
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
| `BEAUTY` | Beauty | 0 | Arrange the new triangles evenly (slow) |
| `CLIP` | Clip | 1 | Split the polygons with an ear clipping algorithm |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.mesh.html#bpy.ops.mesh.quads_convert_to_tris). Individual endpoint not verified.
