---
title: "bpy.ops.sequencer.strip_color_tag_set"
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

# bpy.ops.sequencer.strip_color_tag_set

Related: [sequencer namespace](../../Namespaces/sequencer.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Set a color tag for the selected strips

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SEQUENCER_OT_strip_color_tag_set` |
| Display name | Set Color Tag |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `color` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Color Tag" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "NONE" |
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
| `NONE` | None | -1 | Assign no color tag to the collection |
| `COLOR_01` | Color 01 | 0 |  |
| `COLOR_02` | Color 02 | 1 |  |
| `COLOR_03` | Color 03 | 2 |  |
| `COLOR_04` | Color 04 | 3 |  |
| `COLOR_05` | Color 05 | 4 |  |
| `COLOR_06` | Color 06 | 5 |  |
| `COLOR_07` | Color 07 | 6 |  |
| `COLOR_08` | Color 08 | 7 |  |
| `COLOR_09` | Color 09 | 8 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.sequencer.html#bpy.ops.sequencer.strip_color_tag_set). Individual endpoint not verified.
