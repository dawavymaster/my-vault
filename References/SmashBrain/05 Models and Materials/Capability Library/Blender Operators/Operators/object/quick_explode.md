---
title: "bpy.ops.object.quick_explode"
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

# bpy.ops.object.quick_explode

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Make selected objects explode

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_quick_explode` |
| Display name | Quick Explode |
| RNA base | `OperatorProperties` |
| Keyword-property records | 7 |

## Parameters

### `style` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Explode Style" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "EXPLODE" |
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
| `EXPLODE` | Explode | 0 |  |
| `BLEND` | Blend | 1 |  |

### `amount` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Number of Pieces" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 100 |
| `hard_min` | 2 |
| `hard_max` | 10000 |
| `soft_min` | 2 |
| `soft_max` | 10000 |
| `step` | 1 |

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

### `frame_duration` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Duration" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 50 |
| `hard_min` | 1 |
| `hard_max` | 300000 |
| `soft_min` | 1 |
| `soft_max` | 10000 |
| `step` | 1 |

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

### `frame_start` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Start Frame" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1 |
| `hard_min` | 1 |
| `hard_max` | 300000 |
| `soft_min` | 1 |
| `soft_max` | 10000 |
| `step` | 1 |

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

### `frame_end` — INT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "End Frame" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 10 |
| `hard_min` | 1 |
| `hard_max` | 300000 |
| `soft_min` | 1 |
| `soft_max` | 10000 |
| `step` | 1 |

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

### `velocity` — FLOAT

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Outwards Velocity" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 0.0 |
| `hard_max` | 300000.0 |
| `soft_min` | 0.0 |
| `soft_max` | 10.0 |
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

### `fade` — BOOLEAN

Fade the pieces over time

| Metadata | Value |
| --- | --- |
| `name` | "Fade" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.quick_explode). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/object_quick_effects.py](../../Sources/scripts/startup/bl_operators/object_quick_effects.py), class `QuickExplode`, line 207; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
