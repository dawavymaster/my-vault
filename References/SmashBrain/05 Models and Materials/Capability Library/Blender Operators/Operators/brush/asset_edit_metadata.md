---
title: "bpy.ops.brush.asset_edit_metadata"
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

# bpy.ops.brush.asset_edit_metadata

Related: [brush namespace](../../Namespaces/brush.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Edit asset information like the catalog, preview image, tags, or author

| Identity | Captured value |
| --- | --- |
| RNA identifier | `BRUSH_OT_asset_edit_metadata` |
| Display name | Edit Metadata |
| RNA base | `OperatorProperties` |
| Keyword-property records | 3 |

## Parameters

### `catalog_path` — STRING

The asset's catalog path

| Metadata | Value |
| --- | --- |
| `name` | "Catalog" |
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

### `author` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Author" |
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

### `description` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Description" |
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
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.brush.html#bpy.ops.brush.asset_edit_metadata). Individual endpoint not verified.
