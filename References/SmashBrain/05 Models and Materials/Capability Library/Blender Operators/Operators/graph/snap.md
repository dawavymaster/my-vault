---
title: "bpy.ops.graph.snap"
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

# bpy.ops.graph.snap

Related: [graph namespace](../../Namespaces/graph.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Snap selected keyframes to the chosen times/values

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GRAPH_OT_snap` |
| Display name | Snap Keys |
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
| `default` | "CFRA" |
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
| `CFRA` | Selection to Current Frame | 1 | Snap selected keyframes to the current frame |
| `VALUE` | Selection to Cursor Value | 6 | Set values of selected keyframes to the cursor value (Y/Horizontal component) |
| `NEAREST_FRAME` | Selection to Nearest Frame | 2 | Snap selected keyframes to the nearest (whole) frame (use to fix accidental subframe offsets) |
| `NEAREST_SECOND` | Selection to Nearest Second | 3 | Snap selected keyframes to the nearest second |
| `NEAREST_MARKER` | Selection to Nearest Marker | 4 | Snap selected keyframes to the nearest marker |
| `HORIZONTAL` | Flatten Handles | 5 | Flatten handles for a smoother transition |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.graph.html#bpy.ops.graph.snap). Individual endpoint not verified.
