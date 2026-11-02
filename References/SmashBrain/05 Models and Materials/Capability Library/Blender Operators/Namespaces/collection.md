---
title: "Blender operators — collection"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# collection operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.collection.create](../Operators/collection/create.md) | Create an object collection from selected objects |
| [bpy.ops.collection.export_all](../Operators/collection/export_all.md) | Invoke all configured exporters on this collection |
| [bpy.ops.collection.exporter_export](../Operators/collection/exporter_export.md) | Invoke the export operation |
| [bpy.ops.collection.objects_add_active](../Operators/collection/objects_add_active.md) | Add selected objects to one of the collections the active-object is part of. Optionally add to "All Collections" to ensure selected objects are included in the same collections as the active object |
| [bpy.ops.collection.objects_remove](../Operators/collection/objects_remove.md) | Remove selected objects from a collection |
| [bpy.ops.collection.objects_remove_active](../Operators/collection/objects_remove_active.md) | Remove the object from an object collection that contains the active object |
| [bpy.ops.collection.objects_remove_all](../Operators/collection/objects_remove_all.md) | Remove selected objects from all collections |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.collection.exporter_add` | Add Exporter | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.collection.exporter_remove` | Remove Exporter | Sparse description below four words and no parameter description at least four words; namespace row only. |
