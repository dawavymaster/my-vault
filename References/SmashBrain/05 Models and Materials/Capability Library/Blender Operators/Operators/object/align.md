---
title: "bpy.ops.object.align"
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

# bpy.ops.object.align

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Align objects

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_align` |
| Display name | Align Objects |
| RNA base | `OperatorProperties` |
| Keyword-property records | 4 |

## Parameters

### `bb_quality` — BOOLEAN

Enables high quality but slow calculation of the bounding box for perfect results on complex shape meshes with rotation/scale

| Metadata | Value |
| --- | --- |
| `name` | "High Quality" |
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

### `align_mode` — ENUM

Side of object to use for alignment

| Metadata | Value |
| --- | --- |
| `name` | "Align Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "OPT_2" |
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
| `OPT_1` | Negative Sides | 0 |  |
| `OPT_2` | Centers | 1 |  |
| `OPT_3` | Positive Sides | 2 |  |

### `relative_to` — ENUM

Reference location to align to

| Metadata | Value |
| --- | --- |
| `name` | "Relative To" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "OPT_4" |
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
| `OPT_1` | Scene Origin | 0 | Use the scene origin as the position for the selected objects to align to |
| `OPT_2` | 3D Cursor | 1 | Use the 3D cursor as the position for the selected objects to align to |
| `OPT_3` | Selection | 2 | Use the selected objects as the position for the selected objects to align to |
| `OPT_4` | Active | 3 | Use the active object as the position for the selected objects to align to |

### `align_axis` — ENUM

Align to axis

| Metadata | Value |
| --- | --- |
| `name` | "Align" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default_flag` | [] |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": true,
  "is_hidden": false,
  "is_skip_save": false,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": false,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `X` | X | 1 |  |
| `Y` | Y | 2 |  |
| `Z` | Z | 4 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.align). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/object_align.py](../../Sources/scripts/startup/bl_operators/object_align.py), class `AlignObjects`, line 335; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
