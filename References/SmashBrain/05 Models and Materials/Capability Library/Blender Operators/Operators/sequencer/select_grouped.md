---
title: "bpy.ops.sequencer.select_grouped"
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

# bpy.ops.sequencer.select_grouped

Related: [sequencer namespace](../../Namespaces/sequencer.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Select all strips grouped by various properties

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SEQUENCER_OT_select_grouped` |
| Display name | Select Grouped |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "TYPE" |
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
| `TYPE` | Type | 0 | Shared strip type |
| `TYPE_BASIC` | Global Type | 1 | All strips of same basic type (graphical or sound) |
| `TYPE_EFFECT` | Effect Type | 2 | Shared strip effect type (if active strip is not an effect one, select all non-effect strips) |
| `DATA` | Data | 3 | Shared data (scene, image, sound, etc.) |
| `EFFECT` | Effect | 4 | Shared effects |
| `EFFECT_LINK` | Effect/Linked | 5 | Other strips affected by the active one (sharing some time, and below or effect-assigned) |
| `OVERLAP` | Overlap | 6 | Overlapping time |

### `extend` — BOOLEAN

Extend selection instead of deselecting everything first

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

### `use_active_channel` — BOOLEAN

Only consider strips on the same channel as the active one

| Metadata | Value |
| --- | --- |
| `name` | "Same Channel" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.sequencer.html#bpy.ops.sequencer.select_grouped). Individual endpoint not verified.
