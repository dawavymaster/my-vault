---
title: "bpy.ops.object.duplicate"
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

# bpy.ops.object.duplicate

Related: [object namespace](../../Namespaces/object.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Duplicate selected objects

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OBJECT_OT_duplicate` |
| Display name | Duplicate Objects |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `linked` — BOOLEAN

Duplicate object but not object data, linking to the original data

| Metadata | Value |
| --- | --- |
| `name` | "Linked" |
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

### `mode` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "TRANSLATION" |
| `default_validation` | "matches-static-enum-identifiers" |

Property flags (not operator registration options):

```json
{
  "is_readonly": false,
  "is_required": false,
  "is_enum_flag": false,
  "is_hidden": true,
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
| `INIT` | Init | -1 |  |
| `DUMMY` | Dummy | 0 |  |
| `TRANSLATION` | Translation | 1 |  |
| `ROTATION` | Rotation | 2 |  |
| `RESIZE` | Resize | 3 |  |
| `SKIN_RESIZE` | Skin Resize | 4 |  |
| `TOSPHERE` | To Sphere | 5 |  |
| `SHEAR` | Shear | 6 |  |
| `BEND` | Bend | 7 |  |
| `SHRINKFATTEN` | Shrink/Fatten | 8 |  |
| `TILT` | Tilt | 9 |  |
| `TRACKBALL` | Trackball | 10 |  |
| `PUSHPULL` | Push/Pull | 11 |  |
| `CREASE` | Crease | 12 |  |
| `VERTEX_CREASE` | Vertex Crease | 13 |  |
| `MIRROR` | Mirror | 14 |  |
| `BONE_SIZE` | Bone Size | 15 |  |
| `BONE_ENVELOPE` | Bone Envelope | 16 |  |
| `BONE_ENVELOPE_DIST` | Bone Envelope Distance | 33 |  |
| `CURVE_SHRINKFATTEN` | Curve Shrink/Fatten | 17 |  |
| `MASK_SHRINKFATTEN` | Mask Shrink/Fatten | 18 |  |
| `BONE_ROLL` | Bone Roll | 19 |  |
| `TIME_TRANSLATE` | Time Translate | 20 |  |
| `TIME_SLIDE` | Time Slide | 21 |  |
| `TIME_SCALE` | Time Scale | 22 |  |
| `TIME_EXTEND` | Time Extend | 23 |  |
| `BAKE_TIME` | Bake Time | 26 |  |
| `BWEIGHT` | Bevel Weight | 28 |  |
| `ALIGN` | Align | 29 |  |
| `EDGESLIDE` | Edge Slide | 30 |  |
| `SEQSLIDE` | Sequence Slide | 32 |  |
| `GPENCIL_OPACITY` | Grease Pencil Opacity | 35 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.object.html#bpy.ops.object.duplicate). Individual endpoint not verified.
