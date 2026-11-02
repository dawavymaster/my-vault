---
title: "bpy.ops.text.resolve_conflict"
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

# bpy.ops.text.resolve_conflict

Related: [text namespace](../../Namespaces/text.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

When external text is out of sync, resolve the conflict

| Identity | Captured value |
| --- | --- |
| RNA identifier | `TEXT_OT_resolve_conflict` |
| Display name | Resolve Conflict |
| RNA base | `OperatorProperties` |
| Keyword-property records | 1 |

## Parameters

### `resolution` — ENUM

How to solve conflict due to differences in internal and external text

| Metadata | Value |
| --- | --- |
| `name` | "Resolution" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "IGNORE" |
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
| `IGNORE` | Ignore | 0 |  |
| `RELOAD` | Reload | 1 |  |
| `SAVE` | Save | 2 |  |
| `MAKE_INTERNAL` | Make Internal | 3 |  |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.text.html#bpy.ops.text.resolve_conflict). Individual endpoint not verified.
