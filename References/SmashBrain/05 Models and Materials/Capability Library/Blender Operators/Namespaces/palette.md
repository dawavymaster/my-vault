---
title: "Blender operators — palette"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# palette operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.palette.color_add](../Operators/palette/color_add.md) | Add new color to active palette |
| [bpy.ops.palette.color_delete](../Operators/palette/color_delete.md) | Remove active color from palette |
| [bpy.ops.palette.color_move](../Operators/palette/color_move.md) | Move the active Color up/down in the list |
| [bpy.ops.palette.extract_from_image](../Operators/palette/extract_from_image.md) | Extract all colors used in Image and create a Palette |
| [bpy.ops.palette.join](../Operators/palette/join.md) | Join Palette Swatches |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.palette.new` | Add new palette | Sparse description below four words and no parameter description at least four words; namespace row only. |
| `bpy.ops.palette.sort` | Sort Palette Colors | Sparse description below four words and no parameter description at least four words; namespace row only. |
