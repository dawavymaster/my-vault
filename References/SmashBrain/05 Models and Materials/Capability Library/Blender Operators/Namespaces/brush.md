---
title: "Blender operators — brush"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# brush operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.brush.asset_activate](../Operators/brush/asset_activate.md) | Activate a brush asset as current sculpt and paint tool |
| [bpy.ops.brush.asset_delete](../Operators/brush/asset_delete.md) | Delete the active brush asset |
| [bpy.ops.brush.asset_edit_metadata](../Operators/brush/asset_edit_metadata.md) | Edit asset information like the catalog, preview image, tags, or author |
| [bpy.ops.brush.asset_load_preview](../Operators/brush/asset_load_preview.md) | Choose a preview image for the brush |
| [bpy.ops.brush.asset_revert](../Operators/brush/asset_revert.md) | Revert the active brush settings to the default values from the asset library |
| [bpy.ops.brush.asset_save](../Operators/brush/asset_save.md) | Update the active brush asset in the asset library with current settings |
| [bpy.ops.brush.asset_save_as](../Operators/brush/asset_save_as.md) | Save a copy of the active brush asset into the default asset library, and make it the active brush |
| [bpy.ops.brush.scale_size](../Operators/brush/scale_size.md) | Change brush size by a scalar |
| [bpy.ops.brush.sculpt_curves_falloff_preset](../Operators/brush/sculpt_curves_falloff_preset.md) | Set Curve Falloff Preset |
| [bpy.ops.brush.stencil_control](../Operators/brush/stencil_control.md) | Control the stencil brush |
| [bpy.ops.brush.stencil_fit_image_aspect](../Operators/brush/stencil_fit_image_aspect.md) | When using an image texture, adjust the stencil size to fit the image aspect ratio |
| [bpy.ops.brush.stencil_reset_transform](../Operators/brush/stencil_reset_transform.md) | Reset the stencil transformation to the default |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.brush.curve_preset` | Set brush shape | Sparse description below four words and no parameter description at least four words; namespace row only. |
