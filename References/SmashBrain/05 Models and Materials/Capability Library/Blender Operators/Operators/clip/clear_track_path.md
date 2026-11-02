---
title: "bpy.ops.clip.clear_track_path"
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

# bpy.ops.clip.clear_track_path

Related: [clip namespace](../../Namespaces/clip.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Clear tracks after/before current position or clear the whole track

| Identity | Captured value |
| --- | --- |
| RNA identifier | `CLIP_OT_clear_track_path` |
| Display name | Clear Track Path |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `action` — ENUM

Clear action to execute

| Metadata | Value |
| --- | --- |
| `name` | "Action" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "REMAINED" |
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
| `UPTO` | Clear Up To | 0 | Clear path up to current frame |
| `REMAINED` | Clear Remained | 1 | Clear path at remaining frames (after current) |
| `ALL` | Clear All | 2 | Clear the whole path |

### `clear_active` — BOOLEAN

Clear active track only instead of all selected tracks

| Metadata | Value |
| --- | --- |
| `name` | "Clear Active" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.clip.html#bpy.ops.clip.clear_track_path). Individual endpoint not verified.
