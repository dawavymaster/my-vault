---
title: "bpy.ops.curves.set_selection_domain"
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

# bpy.ops.curves.set_selection_domain

Related: [curves namespace](../../Namespaces/curves.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Change the mode used for selection masking in curves sculpt mode

| Identity | Captured value |
| --- | --- |
| RNA identifier | `CURVES_OT_set_selection_domain` |
| Display name | Set Select Mode |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `domain` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Domain" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "POINT" |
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
| `POINT` | Control Point | 0 |  |
| `CURVE` | Curve | 4 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.curves.html#bpy.ops.curves.set_selection_domain). Individual endpoint not verified.
