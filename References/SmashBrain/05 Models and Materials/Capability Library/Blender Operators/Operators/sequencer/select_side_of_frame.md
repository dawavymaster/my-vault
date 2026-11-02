---
title: "bpy.ops.sequencer.select_side_of_frame"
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

# bpy.ops.sequencer.select_side_of_frame

Related: [sequencer namespace](../../Namespaces/sequencer.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Select strips relative to the current frame

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SEQUENCER_OT_select_side_of_frame` |
| Display name | Select Side of Frame |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `extend` — BOOLEAN

Extend the selection

| Metadata | Value |
| --- | --- |
| `name` | "Extend" |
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

### `side` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Side" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "LEFT" |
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
| `LEFT` | Left | -1 | Select to the left of the current frame |
| `RIGHT` | Right | 1 | Select to the right of the current frame |
| `CURRENT` | Current Frame | 2 | Select intersecting with the current frame |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.sequencer.html#bpy.ops.sequencer.select_side_of_frame). Individual endpoint not verified.
