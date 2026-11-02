---
title: "bpy.ops.scene.freestyle_add_face_marks_to_keying_set"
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

# bpy.ops.scene.freestyle_add_face_marks_to_keying_set

Related: [scene namespace](../../Namespaces/scene.md) · [Reading contract](../../METHOD.md) · [Provenance](../../LICENSE-AND-PROVENANCE.md)

## Installed description

Add the data paths to the Freestyle Face Mark property of selected polygons to the active keying set

| Identity | Captured value |
| --- | --- |
| RNA identifier | `SCENE_OT_freestyle_add_face_marks_to_keying_set` |
| Display name | Add Face Marks to Keying Set |
| RNA base | `OperatorProperties` |
| Keyword-property records | 0 |

## Parameters

No keyword properties were exposed by this operator RNA. This does not mean the operation is context-free.

## Context and evidence boundary

Registered metadata is not a successful `poll()`, invocation, undo or execution. No poll or operator was called. Area, region, mode, selection and active-data requirements remain operation-specific and untested here. See [Operator.poll](../../../Blender%20Members/Types/Operator/function-poll.md) and [Context](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/Context.md).

This card preserves installed metadata; it is not an authored tutorial, a safety approval or a production recipe. Defaults and numeric ranges describe RNA, not a guarantee that every combination is meaningful. Operator `bl_options` and complete context predicates are not inferred from property flags.

## Source

- Blender 4.4.3, build `802179c51ccc`; [raw extraction](../../Records/operator-snapshot.json).
- Expected official versioned lookup: [operator documentation](https://docs.blender.org/api/4.4/bpy.ops.scene.html#bpy.ops.scene.freestyle_add_face_marks_to_keying_set). Individual endpoint not verified.
- Installed declaration [startup/bl_operators/freestyle.py](../../Sources/scripts/startup/bl_operators/freestyle.py), class `SCENE_OT_freestyle_add_face_marks_to_keying_set`, line 156; source notice GPL-2.0-or-later. Declaration matched syntactically, not behaviorally reviewed.
