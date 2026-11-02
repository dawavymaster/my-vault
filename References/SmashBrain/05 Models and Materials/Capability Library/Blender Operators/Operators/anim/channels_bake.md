---
title: "bpy.ops.anim.channels_bake"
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

# bpy.ops.anim.channels_bake

Related: [anim namespace](../../Namespaces/anim.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Create keyframes following the current shape of F-Curves of selected channels

| Identity | Captured value |
| --- | --- |
| RNA identifier | `ANIM_OT_channels_bake` |
| Display name | Bake Channels |
| RNA base | `OperatorProperties` |
| Keyword-property records | 5 |

## Parameters

### `range` — INT

The range in which to create new keys

| Metadata | Value |
| --- | --- |
| `name` | "Frame Range" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_array` | [0, 0] |
| `array_length` | 2 |
| `array_dimensions` | [2, 0, 0] |
| `hard_min` | -2147483648 |
| `hard_max` | 2147483647 |
| `soft_min` | 0 |
| `soft_max` | 2147483647 |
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
  "is_array": true
}
```

### `step` — FLOAT

At which interval to add keys

| Metadata | Value |
| --- | --- |
| `name` | "Frame Step" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 1.0 |
| `hard_min` | 0.009999999776482582 |
| `hard_max` | 3.4028234663852886e+38 |
| `soft_min` | 1.0 |
| `soft_max` | 16.0 |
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

### `remove_outside_range` — BOOLEAN

Removes keys outside the given range, leaving only the newly baked

| Metadata | Value |
| --- | --- |
| `name` | "Remove Outside Range" |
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

### `interpolation_type` — ENUM

Choose the interpolation type with which new keys will be added

| Metadata | Value |
| --- | --- |
| `name` | "Interpolation Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "BEZIER" |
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
| `BEZIER` | Bézier | 2 | New keys will be Bézier |
| `LIN` | Linear | 1 | New keys will be linear |
| `CONST` | Constant | 0 | New keys will be constant |

### `bake_modifiers` — BOOLEAN

Bake Modifiers into keyframes and delete them after

| Metadata | Value |
| --- | --- |
| `name` | "Bake Modifiers" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.anim.html#bpy.ops.anim.channels_bake). Individual endpoint not verified.
