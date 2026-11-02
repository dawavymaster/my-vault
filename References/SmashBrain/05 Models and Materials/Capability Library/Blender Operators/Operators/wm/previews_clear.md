---
title: "bpy.ops.wm.previews_clear"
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

# bpy.ops.wm.previews_clear

Related: [wm namespace](../../Namespaces/wm.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Clear data-block previews (only for some types like objects, materials, textures, etc.)

| Identity | Captured value |
| --- | --- |
| RNA identifier | `WM_OT_previews_clear` |
| Display name | Clear Data-Block Previews |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `id_type` — ENUM

Which data-block previews to clear

| Metadata | Value |
| --- | --- |
| `name` | "Data-Block Type" |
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
  "is_animatable": true,
  "is_overridable": false
}
```

Static enum items; dynamic/context choices are not evaluated:

| Identifier | Label | Value | Description |
| --- | --- | --- | --- |
| `ALL` | All Types | 0 |  |
| `GEOMETRY` | All Geometry Types | 1 | Clear previews for scenes, collections and objects |
| `SHADING` | All Shading Types | 2 | Clear previews for materials, lights, worlds, textures and images |
| `SCENE` | Scenes | 3 |  |
| `COLLECTION` | Collections | 4 |  |
| `OBJECT` | Objects | 5 |  |
| `MATERIAL` | Materials | 6 |  |
| `LIGHT` | Lights | 7 |  |
| `WORLD` | Worlds | 8 |  |
| `TEXTURE` | Textures | 9 |  |
| `IMAGE` | Images | 10 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.wm.html#bpy.ops.wm.previews_clear). Individual endpoint not verified.
