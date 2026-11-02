---
title: "bpy.ops.uv.lightmap_pack"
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

# bpy.ops.uv.lightmap_pack

Related: [uv namespace](../../Namespaces/uv.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Pack each face's UVs into the UV bounds

| Identity | Captured value |
| --- | --- |
| RNA identifier | `UV_OT_lightmap_pack` |
| Display name | Lightmap Pack |
| RNA base | `OperatorProperties` |
| Keyword-property records | 5 |

## Parameters

### `PREF_CONTEXT` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Selection" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SEL_FACES" |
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
| `SEL_FACES` | Selected Faces | 0 | Space all UVs evenly |
| `ALL_FACES` | All Faces | 1 | Average space UVs edge length of each loop |

### `PREF_PACK_IN_ONE` — BOOLEAN

Objects share texture space, map all objects into a single UV map

| Metadata | Value |
| --- | --- |
| `name` | "Share Texture Space" |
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

### `PREF_NEW_UVLAYER` — BOOLEAN

Create a new UV map for every mesh packed

| Metadata | Value |
| --- | --- |
| `name` | "New UV Map" |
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

### `PREF_BOX_DIV` — INT

Quality of the packing. Higher values will be slower but waste less space

| Metadata | Value |
| --- | --- |
| `name` | "Pack Quality" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 12 |
| `hard_min` | 1 |
| `hard_max` | 48 |
| `soft_min` | 1 |
| `soft_max` | 48 |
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

### `PREF_MARGIN_DIV` — FLOAT

Size of the margin as a division of the UV

| Metadata | Value |
| --- | --- |
| `name` | "Margin" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | 0.10000000149011612 |
| `hard_min` | 0.0010000000474974513 |
| `hard_max` | 1.0 |
| `soft_min` | 0.0010000000474974513 |
| `soft_max` | 1.0 |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.uv.html#bpy.ops.uv.lightmap_pack). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/uvcalc_lightmap.py](../../Sources/scripts/startup/bl_operators/uvcalc_lightmap.py), class `LightMapPack`, line 589; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
