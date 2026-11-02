---
title: "bpy.ops.outliner.liboverride_troubleshoot_operation"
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

# bpy.ops.outliner.liboverride_troubleshoot_operation

Related: [outliner namespace](../../Namespaces/outliner.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Advanced operations over library override to help fix broken hierarchies

| Identity | Captured value |
| --- | --- |
| RNA identifier | `OUTLINER_OT_liboverride_troubleshoot_operation` |
| Display name | Outliner Library Override Troubleshoot Operation |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `type` — ENUM

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "Library Override Troubleshoot Operation" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "OVERRIDE_LIBRARY_RESYNC_HIERARCHY" |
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
| `OVERRIDE_LIBRARY_RESYNC_HIERARCHY` | Resync | 4 | Rebuild the selected local overrides from their linked references, as well as their hierarchies of dependencies |
| `OVERRIDE_LIBRARY_RESYNC_HIERARCHY_ENFORCE` | Resync Enforce | 5 | Rebuild the selected local overrides from their linked references, as well as their hierarchies of dependencies, enforcing these hierarchies to match the linked data (i.e. ignoring existing overrides on data-blocks pointer properties) |
| `OVERRIDE_LIBRARY_DELETE_HIERARCHY` | Delete | 6 | Delete the selected local overrides (including their hierarchies of override dependencies) and relink their usages to the linked data-blocks |

### `selection_set` — ENUM

Over which part of the tree items to apply the operation

| Metadata | Value |
| --- | --- |
| `name` | "Selection Set" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SELECTED" |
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
| `SELECTED` | Selected | 0 | Apply the operation over selected data-blocks only |
| `CONTENT` | Content | 1 | Apply the operation over content of the selected items only (the data-blocks in their sub-tree) |
| `SELECTED_AND_CONTENT` | Selected & Content | 2 | Apply the operation over selected data-blocks and all their dependencies |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.outliner.html#bpy.ops.outliner.liboverride_troubleshoot_operation). Individual endpoint not verified.
