---
title: "bpy.ops.graph.paste"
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

# bpy.ops.graph.paste

Related: [graph namespace](../../Namespaces/graph.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Paste keyframes from the internal clipboard for the selected channels, starting on the current frame

| Identity | Captured value |
| --- | --- |
| RNA identifier | `GRAPH_OT_paste` |
| Display name | Paste Keyframes |
| RNA base | `OperatorProperties` |
| Keyword-property records | 4 |

## Parameters

### `offset` — ENUM

Paste time offset of keys

| Metadata | Value |
| --- | --- |
| `name` | "Frame Offset" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "START" |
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
| `START` | Frame Start | 0 | Paste keys starting at current frame |
| `END` | Frame End | 1 | Paste keys ending at current frame |
| `RELATIVE` | Frame Relative | 2 | Paste keys relative to the current frame when copying |
| `NONE` | No Offset | 3 | Paste keys from original time |

### `value_offset` — ENUM

Paste keys with a value offset

| Metadata | Value |
| --- | --- |
| `name` | "Value Offset" |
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
| `LEFT_KEY` | Left Key | 0 | Paste keys with the first key matching the key left of the cursor |
| `RIGHT_KEY` | Right Key | 1 | Paste keys with the last key matching the key right of the cursor |
| `CURRENT_FRAME` | Current Frame Value | 2 | Paste keys relative to the value of the curve under the cursor |
| `CURSOR_VALUE` | Cursor Value | 3 | Paste keys relative to the Y-Position of the cursor |
| `NONE` | No Offset | 4 | Paste keys with the same value as they were copied |

### `merge` — ENUM

Method of merging pasted keys and existing

| Metadata | Value |
| --- | --- |
| `name` | "Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "MIX" |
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
| `MIX` | Mix | 0 | Overlay existing with new keys |
| `OVER_ALL` | Overwrite All | 1 | Replace all keys |
| `OVER_RANGE` | Overwrite Range | 2 | Overwrite keys in pasted range |
| `OVER_RANGE_ALL` | Overwrite Entire Range | 3 | Overwrite keys in pasted range, using the range of all copied keys |

### `flipped` — BOOLEAN

Paste keyframes from mirrored bones if they exist

| Metadata | Value |
| --- | --- |
| `name` | "Flipped" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.graph.html#bpy.ops.graph.paste). Individual endpoint not verified.
