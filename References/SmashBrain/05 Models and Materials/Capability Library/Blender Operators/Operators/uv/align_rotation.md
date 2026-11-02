---
title: "bpy.ops.uv.align_rotation"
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

# bpy.ops.uv.align_rotation

Related: [uv namespace](../../Namespaces/uv.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Align the UV island's rotation

| Identity | Captured value |
| --- | --- |
| RNA identifier | `UV_OT_align_rotation` |
| Display name | Align Rotation |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `method` — ENUM

Method to calculate rotation angle

| Metadata | Value |
| --- | --- |
| `name` | "Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "AUTO" |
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
| `AUTO` | Auto | 0 | Align from all edges |
| `EDGE` | Edge | 1 | Only selected edges |
| `GEOMETRY` | Geometry | 2 | Align to Geometry axis |

### `axis` — ENUM

Axis to align to

| Metadata | Value |
| --- | --- |
| `name` | "Axis" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "X" |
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
| `X` | X | 0 | X axis |
| `Y` | Y | 1 | Y axis |
| `Z` | Z | 2 | Z axis |

### `correct_aspect` — BOOLEAN

Take image aspect ratio into account

| Metadata | Value |
| --- | --- |
| `name` | "Correct Aspect" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.uv.html#bpy.ops.uv.align_rotation). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/uvcalc_transform.py](../../Sources/scripts/startup/bl_operators/uvcalc_transform.py), class `AlignUVRotation`, line 269; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
