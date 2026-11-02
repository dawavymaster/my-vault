---
title: "bpy.ops.ui.eyedropper_driver"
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

# bpy.ops.ui.eyedropper_driver

Related: [ui namespace](../../Namespaces/ui.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Pick a property to use as a driver target

| Identity | Captured value |
| --- | --- |
| RNA identifier | `UI_OT_eyedropper_driver` |
| Display name | Eyedropper Driver |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `mapping_type` — ENUM

Method used to match target and driven properties

| Metadata | Value |
| --- | --- |
| `name` | "Mapping Type" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "SINGLE_MANY" |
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
| `SINGLE_MANY` | All from Target | 0 | Drive all components of this property using the target picked |
| `DIRECT` | Single from Target | 1 | Drive this component of this property using the target picked |
| `MATCH` | Match Indices | 2 | Create drivers for each pair of corresponding elements |
| `NONE_ALL` | Manually Create Later | 4 | Create drivers for all properties without assigning any targets yet |
| `NONE_SINGLE` | Manually Create Later (Single) | 3 | Create driver for this property only and without assigning any targets yet |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.ui.html#bpy.ops.ui.eyedropper_driver). Individual endpoint not verified.
