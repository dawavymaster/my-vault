---
title: "bpy.ops.poselib.asset_modify"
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

# bpy.ops.poselib.asset_modify

Related: [poselib namespace](../../Namespaces/poselib.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Update the selected pose asset in the asset library from the currently selected bones. The mode defines how the asset is updated

| Identity | Captured value |
| --- | --- |
| RNA identifier | `POSELIB_OT_asset_modify` |
| Display name | Modify Pose Asset |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `mode` — ENUM

Specify which parts of the pose asset are overwritten

| Metadata | Value |
| --- | --- |
| `name` | "Overwrite Mode" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "ADJUST" |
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
| `ADJUST` | Adjust | 0 | Update existing channels in the pose asset but don't remove or add any channels |
| `REPLACE` | Replace with Selection | 1 | Completely replace all channels in the pose asset with the current selection |
| `ADD` | Add Selected Bones | 2 | Add channels of the selection to the pose asset. Existing channels will be updated |
| `REMOVE` | Remove Selected Bones | 3 | Remove channels of the selection from the pose asset |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.poselib.html#bpy.ops.poselib.asset_modify). Individual endpoint not verified.
