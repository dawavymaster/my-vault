---
title: "bpy.ops.file.external_operation"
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

# bpy.ops.file.external_operation

Related: [file namespace](../../Namespaces/file.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Perform external operation on a file or folder

| Identity | Captured value |
| --- | --- |
| RNA identifier | `FILE_OT_external_operation` |
| Display name | External File Operation |
| RNA base | `OperatorProperties` |
| Keyword-property records | 2 |

## Parameters

### `filepath` — STRING

*No parameter description exposed.*

| Metadata | Value |
| --- | --- |
| `name` | "File or folder path" |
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
  "is_skip_save": true,
  "is_output": false,
  "is_registered": false,
  "is_registered_optional": false,
  "is_never_none": true,
  "is_library_editable": false,
  "is_animatable": false,
  "is_overridable": false
}
```

### `operation` — ENUM

Operation to perform on the file or path

| Metadata | Value |
| --- | --- |
| `name` | "Operation" |
| `subtype` | "NONE" |
| `unit` | "NONE" |
| `default` | "OPEN" |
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
| `OPEN` | Open | 1 | Open the file |
| `FOLDER_OPEN` | Open Folder | 2 | Open the folder |
| `EDIT` | Edit | 3 | Edit the file |
| `NEW` | New | 4 | Create a new file of this type |
| `FIND` | Find File | 5 | Search for files of this type |
| `SHOW` | Show | 6 | Show this file |
| `PLAY` | Play | 7 | Play this file |
| `BROWSE` | Browse | 8 | Browse this file |
| `PREVIEW` | Preview | 9 | Preview this file |
| `PRINT` | Print | 10 | Print this file |
| `INSTALL` | Install | 11 | Install this file |
| `RUNAS` | Run As User | 12 | Run as specific user |
| `PROPERTIES` | Properties | 13 | Show OS Properties for this item |
| `FOLDER_FIND` | Find in Folder | 14 | Search for items in this folder |
| `CMD` | Command Prompt Here | 15 | Open a command prompt here |

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.file.html#bpy.ops.file.external_operation). Individual endpoint not verified.
