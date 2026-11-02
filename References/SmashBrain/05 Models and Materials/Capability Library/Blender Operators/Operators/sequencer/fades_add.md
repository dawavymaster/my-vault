---
title: "bpy.ops.sequencer.fades_add"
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

# bpy.ops.sequencer.fades_add

Related: [sequencer namespace](../../Namespaces/sequencer.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Adds or updates a fade animation for either visual or audio strips

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SEQUENCER_OT_fades_add` |
| Display name | Add Fades |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `duration_seconds` — FLOAT

Duration of the fade in seconds

| Metadata | Value |
| --- | --- |
| `name` | "Fade Duration" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 0.009999999776482582 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.009999999776482582 |
| `soft_max` | 3.4028234663852886e+38 |
| `step` | 3.0 |
| `precision` | 2 |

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

### `type` — ENUM

Fade in, out, both in and out, to, or from the current frame. Default is both in and out

| Metadata | Value |
| --- | --- |
| `name` | "Fade Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "IN_OUT" |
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
| `IN_OUT` | Fade In and Out | 0 | Fade selected strips in and out |
| `IN` | Fade In | 1 | Fade in selected strips |
| `OUT` | Fade Out | 2 | Fade out selected strips |
| `CURSOR_FROM` | From Current Frame | 3 | Fade from the time cursor to the end of overlapping sequences |
| `CURSOR_TO` | To Current Frame | 4 | Fade from the start of sequences under the time cursor to the current frame |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.sequencer.html#bpy.ops.sequencer.fades_add). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/sequencer.py](../../Sources/scripts/startup/bl_operators/sequencer.py), class `SequencerFadesAdd`, line 173; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
