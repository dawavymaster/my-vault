---
title: "bpy.ops.image.unpack"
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

# bpy.ops.image.unpack

Related: [image namespace](../../Namespaces/image.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Save an image packed in the .blend file to disk

| Identity | Captured value |
| --- | --- |
| RNA identifier | `IMAGE_OT_unpack` |
| Display name | Unpack Image |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `method` — ENUM

How to unpack

| Metadata | Value |
| --- | --- |
| `name` | "Method" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "USE_LOCAL" |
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
| `REMOVE` | Remove Pack | 8 |  |
| `USE_LOCAL` | Use Local File | 5 |  |
| `WRITE_LOCAL` | Write Local File (overwrite existing) | 4 |  |
| `USE_ORIGINAL` | Use Original File | 6 |  |
| `WRITE_ORIGINAL` | Write Original File (overwrite existing) | 3 |  |

### `id` — STRING

Image data-block name to unpack

| Metadata | Value |
| --- | --- |
| `name` | "Image Name" |
| `subtype` | "NONE" |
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

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.image.html#bpy.ops.image.unpack). Individual endpoint not verified.
