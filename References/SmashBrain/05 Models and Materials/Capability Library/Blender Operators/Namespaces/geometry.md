---
title: "Blender operators — geometry"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# geometry operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.geometry.attribute_add](../Operators/geometry/attribute_add.md) | Add attribute to geometry |
| [bpy.ops.geometry.attribute_convert](../Operators/geometry/attribute_convert.md) | Change how the attribute is stored |
| [bpy.ops.geometry.attribute_remove](../Operators/geometry/attribute_remove.md) | Remove attribute from geometry |
| [bpy.ops.geometry.color_attribute_add](../Operators/geometry/color_attribute_add.md) | Add color attribute to geometry |
| [bpy.ops.geometry.color_attribute_convert](../Operators/geometry/color_attribute_convert.md) | Change how the color attribute is stored |
| [bpy.ops.geometry.color_attribute_remove](../Operators/geometry/color_attribute_remove.md) | Remove color attribute from geometry |
| [bpy.ops.geometry.color_attribute_render_set](../Operators/geometry/color_attribute_render_set.md) | Set default color attribute used for rendering |
| [bpy.ops.geometry.execute_node_group](../Operators/geometry/execute_node_group.md) | Execute a node group on geometry |
| [bpy.ops.geometry.geometry_randomization](../Operators/geometry/geometry_randomization.md) | Toggle geometry randomization for debugging purposes |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.geometry.color_attribute_duplicate` | Duplicate color attribute | Sparse description below four words and no parameter description at least four words; namespace row only. |
