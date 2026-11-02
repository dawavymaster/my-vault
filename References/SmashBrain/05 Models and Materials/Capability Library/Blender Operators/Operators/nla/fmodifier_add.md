---
title: "bpy.ops.nla.fmodifier_add"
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

# bpy.ops.nla.fmodifier_add

Related: [nla namespace](../../Namespaces/nla.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add F-Modifier to the active/selected NLA-Strips

| Identity | Captured value |
| --- | --- |
| RNA identifier | `NLA_OT_fmodifier_add` |
| Display name | Add F-Modifier |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NULL" |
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
| `NULL` | Invalid | 0 |  |
| `GENERATOR` | Generator | 1 | Generate a curve using a factorized or expanded polynomial |
| `FNGENERATOR` | Built-In Function | 2 | Generate a curve using standard math functions such as sin and cos |
| `ENVELOPE` | Envelope | 3 | Reshape F-Curve values, e.g. change amplitude of movements |
| `CYCLES` | Cycles | 4 | Cyclic extend/repeat keyframe sequence |
| `NOISE` | Noise | 5 | Add pseudo-random noise on top of F-Curves |
| `LIMITS` | Limits | 8 | Restrict maximum and minimum values of F-Curve |
| `STEPPED` | Stepped Interpolation | 9 | Snap values to nearest grid step, e.g. for a stop-motion look |

### `only_active` — BOOLEAN

Only add a F-Modifier of the specified type to the active strip

| Metadata | Value |
| --- | --- |
| `name` | "Only Active" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | true |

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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.nla.html#bpy.ops.nla.fmodifier_add). Individual endpoint not verified.
