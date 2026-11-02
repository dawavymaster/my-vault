---
title: "bpy.ops.console.autocomplete"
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

# bpy.ops.console.autocomplete

Related: [console namespace](../../Namespaces/console.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Evaluate the namespace up until the cursor and give a list of options or complete the name if there is only one

| Identity | Captured value |
| --- | --- |
| RNA identifier | `CONSOLE_OT_autocomplete` |
| Display name | Console Autocomplete |
| RNA base | `OperatorProperties` |
| Keyword-property records | 0 |

## Parameters

No keyword properties were exposed by this operator RNA. This does not mean the operation is context-free.

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.console.html#bpy.ops.console.autocomplete). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/console.py](../../Sources/scripts/startup/bl_operators/console.py), class `ConsoleAutocomplete`, line 51; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
