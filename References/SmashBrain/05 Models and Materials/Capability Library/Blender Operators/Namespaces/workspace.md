---
title: "Blender operators — workspace"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# workspace operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.workspace.add](../Operators/workspace/add.md) | Add a new workspace by duplicating the current one or appending one from the user configuration |
| [bpy.ops.workspace.append_activate](../Operators/workspace/append_activate.md) | Append a workspace and make it the active one in the current window |
| [bpy.ops.workspace.delete](../Operators/workspace/delete.md) | Delete the active workspace |
| [bpy.ops.workspace.duplicate](../Operators/workspace/duplicate.md) | Add a new workspace |
| [bpy.ops.workspace.reorder_to_back](../Operators/workspace/reorder_to_back.md) | Reorder workspace to be last in the list |
| [bpy.ops.workspace.reorder_to_front](../Operators/workspace/reorder_to_front.md) | Reorder workspace to be first in the list |
| [bpy.ops.workspace.scene_pin_toggle](../Operators/workspace/scene_pin_toggle.md) | Remember the last used scene for the current workspace and switch to it whenever this workspace is activated again |
