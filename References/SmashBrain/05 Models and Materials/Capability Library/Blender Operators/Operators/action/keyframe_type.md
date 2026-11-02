---
title: "bpy.ops.action.keyframe_type"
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

# bpy.ops.action.keyframe_type

Related: [action namespace](../../Namespaces/action.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Set type of keyframe for the selected keyframes

| Identity | Captured value |
| --- | --- |
| RNA identifier | `ACTION_OT_keyframe_type` |
| Display name | Set Keyframe Type |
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
| `default` | "KEYFRAME" |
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
| `KEYFRAME` | Keyframe | 0 | Normal keyframe, e.g. for key poses |
| `BREAKDOWN` | Breakdown | 2 | A breakdown pose, e.g. for transitions between key poses |
| `MOVING_HOLD` | Moving Hold | 4 | A keyframe that is part of a moving hold |
| `EXTREME` | Extreme | 1 | An "extreme" pose, or some other purpose as needed |
| `JITTER` | Jitter | 3 | A filler or baked keyframe for keying on ones, or some other purpose as needed |
| `GENERATED` | Generated | 5 | A key generated automatically by a tool, not manually created |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.action.html#bpy.ops.action.keyframe_type). Individual endpoint not verified.
