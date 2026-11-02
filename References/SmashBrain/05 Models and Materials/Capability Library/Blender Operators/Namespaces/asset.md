---
title: "Blender operators — asset"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# asset operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.asset.assign_action](../Operators/asset/assign_action.md) | Set this pose Action as active Action on the active Object |
| [bpy.ops.asset.bundle_install](../Operators/asset/bundle_install.md) | Copy the current .blend file into an Asset Library. Only works on standalone .blend files (i.e. when no other files are referenced) |
| [bpy.ops.asset.catalog_delete](../Operators/asset/catalog_delete.md) | Remove an asset catalog from the asset library (contained assets will not be affected and show up as unassigned) |
| [bpy.ops.asset.catalog_new](../Operators/asset/catalog_new.md) | Create a new catalog to put assets in |
| [bpy.ops.asset.catalog_redo](../Operators/asset/catalog_redo.md) | Redo the last undone edit to the asset catalogs |
| [bpy.ops.asset.catalog_undo](../Operators/asset/catalog_undo.md) | Undo the last edit to the asset catalogs |
| [bpy.ops.asset.catalog_undo_push](../Operators/asset/catalog_undo_push.md) | Store the current state of the asset catalogs in the undo buffer |
| [bpy.ops.asset.catalogs_save](../Operators/asset/catalogs_save.md) | Make any edits to any catalogs permanent by writing the current set up to the asset library |
| [bpy.ops.asset.clear](../Operators/asset/clear.md) | Delete all asset metadata and turn the selected asset data-blocks back into normal data-blocks |
| [bpy.ops.asset.clear_single](../Operators/asset/clear_single.md) | Delete all asset metadata and turn the asset data-block back into a normal data-block |
| [bpy.ops.asset.library_refresh](../Operators/asset/library_refresh.md) | Reread assets and asset catalogs from the asset library on disk |
| [bpy.ops.asset.mark](../Operators/asset/mark.md) | Enable easier reuse of selected data-blocks through the Asset Browser, with the help of customizable metadata (like previews, descriptions and tags) |
| [bpy.ops.asset.mark_single](../Operators/asset/mark_single.md) | Enable easier reuse of a data-block through the Asset Browser, with the help of customizable metadata (like previews, descriptions and tags) |
| [bpy.ops.asset.open_containing_blend_file](../Operators/asset/open_containing_blend_file.md) | Open the blend file that contains the active asset |
| [bpy.ops.asset.tag_add](../Operators/asset/tag_add.md) | Add a new keyword tag to the active asset |
| [bpy.ops.asset.tag_remove](../Operators/asset/tag_remove.md) | Remove an existing keyword tag from the active asset |
