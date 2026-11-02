---
title: "bpy.ops.uv.align"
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

# bpy.ops.uv.align

Related: [uv namespace](../../Namespaces/uv.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Aligns selected UV vertices on a line

| Identity | Captured value |
| --- | --- |
| RNA identifier | `UV_OT_align` |
| Display name | Align |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `axis` — ENUM

Axis to align UV locations on

| Metadata | Value |
| --- | --- |
| `name` | "Axis" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ALIGN_AUTO" |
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
| `ALIGN_S` | Straighten | 0 | Align UV vertices along the line defined by the endpoints |
| `ALIGN_T` | Straighten X | 1 | Align UV vertices, moving them horizontally to the line defined by the endpoints |
| `ALIGN_U` | Straighten Y | 2 | Align UV vertices, moving them vertically to the line defined by the endpoints |
| `ALIGN_AUTO` | Align Auto | 3 | Automatically choose the direction on which there is most alignment already |
| `ALIGN_X` | Align Vertically | 4 | Align UV vertices on a vertical line |
| `ALIGN_Y` | Align Horizontally | 5 | Align UV vertices on a horizontal line |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.uv.html#bpy.ops.uv.align). Individual endpoint not verified.
