---
title: "Blender operators — gpencil"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# gpencil operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.gpencil.annotate](../Operators/gpencil/annotate.md) | Make annotations on the active data |
| [bpy.ops.gpencil.annotation_active_frame_delete](../Operators/gpencil/annotation_active_frame_delete.md) | Delete the active frame for the active Annotation Layer |
| [bpy.ops.gpencil.annotation_add](../Operators/gpencil/annotation_add.md) | Add new Annotation data-block |
| [bpy.ops.gpencil.data_unlink](../Operators/gpencil/data_unlink.md) | Unlink active Annotation data-block |
| [bpy.ops.gpencil.layer_annotation_add](../Operators/gpencil/layer_annotation_add.md) | Add new Annotation layer or note for the active data-block |
| [bpy.ops.gpencil.layer_annotation_move](../Operators/gpencil/layer_annotation_move.md) | Move the active Annotation layer up/down in the list |
| [bpy.ops.gpencil.layer_annotation_remove](../Operators/gpencil/layer_annotation_remove.md) | Remove active Annotation layer |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.gpencil.tint_flip` | Switch tint colors | Sparse description below four words and no parameter description at least four words; namespace row only. |
