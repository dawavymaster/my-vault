---
title: "bpy.ops.grease_pencil.layer_group_color_tag"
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

# bpy.ops.grease_pencil.layer_group_color_tag

Related: [grease_pencil namespace](../../Namespaces/grease_pencil.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Change layer group icon

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GREASE_PENCIL_OT_layer_group_color_tag` |
| Display name | Grease Pencil Group Color Tag |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `color_tag` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Color Tag" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "COLOR1" |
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
| `NONE` | Set Default icon | -1 |  |
| `COLOR1` | Color tag 1 | 0 |  |
| `COLOR2` | Color tag 2 | 1 |  |
| `COLOR3` | Color tag 3 | 2 |  |
| `COLOR4` | Color tag 4 | 3 |  |
| `COLOR5` | Color tag 5 | 4 |  |
| `COLOR6` | Color tag 6 | 5 |  |
| `COLOR7` | Color tag 7 | 6 |  |
| `COLOR8` | Color tag 8 | 7 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.grease_pencil.html#bpy.ops.grease_pencil.layer_group_color_tag). Individual endpoint not verified.
