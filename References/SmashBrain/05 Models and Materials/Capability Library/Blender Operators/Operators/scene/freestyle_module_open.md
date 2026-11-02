---
title: "bpy.ops.scene.freestyle_module_open"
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

# bpy.ops.scene.freestyle_module_open

Related: [scene namespace](../../Namespaces/scene.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Open a style module file

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCENE_OT_freestyle_module_open` |
| Display name | Open Style Module File |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `filepath` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "filepath" |
| `subtype` | "FILE_PATH" |
| `unit` | "NONE" |
| `default` | "" |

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
  "is_never_none": true,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

### `make_internal` — BOOLEAN

Make module file internal after loading

| Metadata | Value |
| --- | --- |
| `name` | "Make internal" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.scene.html#bpy.ops.scene.freestyle_module_open). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/freestyle.py](../../Sources/scripts/startup/bl_operators/freestyle.py), class `SCENE_OT_freestyle_module_open`, line 187; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
