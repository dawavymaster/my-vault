---
title: "bpy.ops.sequencer.retiming_segment_speed_set"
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

# bpy.ops.sequencer.retiming_segment_speed_set

Related: [sequencer namespace](../../Namespaces/sequencer.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Set speed of retimed segment

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SEQUENCER_OT_retiming_segment_speed_set` |
| Display name | Set Speed |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `speed` — FLOAT

New speed of retimed segment

| Metadata | Value |
| --- | --- |
| `name` | "Speed" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 100.0 |
| `hard_min` | 0.0010000000474974513 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 0.10000000149011612 |
| `soft_max` | 3.4028234663852886e+38 |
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

### `keep_retiming` — BOOLEAN

Keep speed of other segments unchanged, change strip length instead

| Metadata | Value |
| --- | --- |
| `name` | "Preserve Current Retiming" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.sequencer.html#bpy.ops.sequencer.retiming_segment_speed_set). Individual endpoint not verified.
