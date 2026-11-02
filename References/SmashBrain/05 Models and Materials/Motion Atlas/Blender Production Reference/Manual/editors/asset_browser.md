---
title: "Asset Browser"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/asset_browser.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/asset_browser.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/asset_browser.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Editors; Asset Browser
# Asset Browser

Section anchor. ^rst-6fe40a1f95b4bc5e

The *Asset Browser* is the main interface for organizing and using assets.
To access it, create a new [area](../interface/window_system/areas.md),
click the *Editor Type* button in its top left corner, and choose
*Asset Browser*.

**See also**
[Asset Libraries](../files/asset_libraries/index.md)
For general information on Blender's asset library system, including how to
[create](../files/asset_libraries/introduction.md#^rst-feed2787b804a17f) and [edit](../files/asset_libraries/introduction.md#^rst-bceb2b281737136a) assets, and design choices.
**[Asset Catalogs](../files/asset_libraries/catalogs.md)**
For organizing assets.
**[Pose Library](../animation/armatures/posing/editing/pose_library.md)**
Built on top of the Asset Browser.

Reference anchor: `bpy.ops.asset.catalog_undo`. ^rst-f4b1d89bbc7e727f

Reference anchor: `bpy.ops.asset.catalog_redo`. ^rst-85154ff0148c891f

## Interface

Section anchor. ^rst-4e5799c40ad60175

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset_browser-gold-material.png).
Asset Browser, showing materials in an asset library.

### Header

Section anchor. ^rst-10ee53851fbbe4f9

#### Import Settings

Section anchor. ^rst-8b95a5260f0b7f9c

Reference anchor: `bpy.types.FileAssetSelectParams.import_method`. ^rst-1dc18807733a0839

**Import Method**
Determines how data is managed when an asset is imported.
This option can be found in the center of the Asset Browser header
(when an asset library other than *Current File* or *Essentials* is selected):

**:Follow Asset or Preferences:**
Use the import method set in the [File Path Preferences](preferences/asset_libraries.md#^rst-a487cdb087c8f418).
**:Link:**
The asset will be [linked](../files/linked_libraries/link_append.md#^rst-096b86673d3d53f4) to the current blend-file, and thus be read-only.
Later changes to the asset file will be reflected in all files that link it.
**:Append:**
The asset and all its dependencies will be [Appended](../files/linked_libraries/link_append.md#^rst-a5277b81c7a4721a) (copied) into the current file.
Dragging a material into the scene three times will result in three independent copies.
Dragging an object into the scene three times will also result in three independent copies.

"Dependencies" in this case means everything the asset refers to.
For an object, this can be its mesh and materials, but also other objects
used by modifiers, constraints, or drivers.

Since the file now has its own copy of the asset, later changes to
the asset file will not be reflected in the file it's appended from.
**:Pack:**
Imports the asset as *linked* data and immediately packs it into the current blend-file.
This ensures that the asset remains available even if the original library data is modified
or becomes unavailable.

Useful for maintaining self-contained files that do not rely on external asset library paths.

Reference anchor: `bpy.types.FileAssetSelectParams.instance_collections_on_link`. ^rst-1be61a700359f5c1

Reference anchor: `bpy.types.FileAssetSelectParams.instance_collections_on_append`. ^rst-983940715dc9e81b

**Instance Collections -- When Linking/Appending**
*Mimics the Instance Collections option when* [appending from the file browser](../files/linked_libraries/link_append.md#^rst-a5277b81c7a4721a)

Some asset types such as collections can be created as an instanced collection.
This is done by enabling the *Instance* option after dragging collection assets into the 3D Viewport.
By enabling these options, an empty object is added that uses an instance of the collection.
If this option is disabled, the full collection hierarchy will be added to the scene.

Collection Assets from the current file will always be instanced.

#### Display Settings

Section anchor. ^rst-c69cce082681166b

Adjusts how assets are displayed in the asset list.

**Display Mode**
Control how files are displayed.

- :Horizontal List: Displays files and folders in a horizontal list.
- :Thumbnails: Shows [previews](file_browser.md#^rst-7b0ee4402f5db471).

Reference anchor: `bpy.types.FileSelectParams.list_display_size`. ^rst-8b5a67dc60dc2ffb

**Preview Size **Horizontal List****
Change the size of thumbnails in list views.

Reference anchor: `bpy.types.FileSelectParams.list_column_size`. ^rst-194e47a3a43f3033

**Column Size **Horizontal List****
The width of columns in horizontal list views.

**Size **Thumbnails****
Changes the size of the preview thumbnails.

**Sort By**
- :Name: Sort the asset list alphabetically.
**:Asset Catalog:**
Sort the asset list so that assets in the same catalog are kept together.
Within a single catalog, assets are ordered by name.
The catalogs are in order of the flattened catalog hierarchy.

Reference anchor: `bpy.types.FileAssetSelectIDFilter`. ^rst-34251546cd46094a

#### Filter

Section anchor. ^rst-47f51b0c0c660f90

Controls which asset types are displayed when browsing an asset library.

Reference anchor: `bpy.types.FileAssetSelectParams.asset_access`. ^rst-149a59f89205e525

**Access**
Filters assets based on whether they are available locally or must be
downloaded from an online asset library.

**:Online and Offline:**
Shows both downloaded assets and assets that are available online.
**:Online Only:**
Shows only assets that are available online and have not yet been
downloaded.
**:Offline Only:**
Shows only assets that are already available locally, either from
local asset libraries or previously downloaded online assets.

### Main Region

Section anchor. ^rst-e12eaab404349052

The center region of the Asset Browser lists the assets contained in the selected catalog.

Click **LMB** to select a single asset. Additionally hold **Ctrl** to add/remove that asset
to/from the selection, or **Shift** to select a range of assets. You can also drag **LMB**
to perform a box select.

The region has a context menu with the following operations:

**Refresh Asset Library **R****
Refreshes the list.
**Clear Asset**
See [bpy.ops.asset.clear](../files/asset_libraries/introduction.md#^rst-038c5b30d765006a).
**Clear Asset (Set Fake User)**
See [assets-clear-set-fake-user](../files/asset_libraries/introduction.md#^rst-0bd9e1ada3e52cb9).
**Open Blend File**
Opens the blend-file containing the asset.
**Display Size**
Changes the size of the preview thumbnails.

### Asset Library Region

Section anchor. ^rst-e50af6c8fcda5d24

The region on the left lets you select an asset library and shows its catalogs.
You can show/hide this region by pressing **T**.

Reference anchor: `bpy.types.FileAssetSelectParams.asset_library_reference`. ^rst-045e3da0d1171352

**Asset Library**
The [asset library](../files/asset_libraries/introduction.md) whose catalogs to show.

- :All Libraries: Show catalogs from all available libraries.
**:Current File:**
Show the catalogs in the current blend-file (even if that file is not yet part of
an asset library). See [asset-library-current-file](../files/asset_libraries/introduction.md#^rst-3b1d67182ccd250b) for more information.
- :Essentials: Show the catalogs that come bundled with Blender.

Any libraries that you added in the [File Path Preferences](preferences/asset_libraries.md#^rst-4441497e40475424)
are listed here too.

Reference anchor: `bpy.ops.asset.bundle_install`. ^rst-5b04ce40e490754d

**Copy Bundle to Asset Library**
Shown when *Asset Library* is set to *Current File* and the current blend-file is an
[asset bundle](asset_browser.md#^rst-38179da9d5cbcc71) that's not yet part of an asset library.

Lets you select a target asset library, then opens a File Browser in that library's root
folder so you can save the current blend-file there. Once saved, the assets in the blend-file
become available as part of the library.

**Catalogs**
[ui-tree-view](../interface/controls/templates/tree_view.md#^rst-b663a8f3cd5bcbb1) that shows the [catalogs](../files/asset_libraries/catalogs.md) of the selected
asset library. A catalog is a group of assets; when you select one, only the assets in that
catalog and its child catalogs will be listed.

You can rename a catalog by double-clicking it, or assign it to a different parent catalog
by dragging and dropping.

Add-ons and features like the [Pose Library](../animation/armatures/posing/editing/pose_library.md)
can show custom panels here.

Reference anchor: `bpy.types.AssetMetaData`. ^rst-e41aed75ff866040

Reference anchor: `editing-asset-metadata`. ^rst-ac77e22850432d4e

### Asset Details Region

Section anchor. ^rst-5ca79d50efe24442

The region on the right shows the metadata of the active asset.
You can show/hide this region by pressing **N** or clicking the gear icon in the header.

*Only metadata of assets contained in the current blend-file can be edited*.

**Name**
The asset's name. Unique for the asset data type within the same blend-file.

Reference anchor: `bpy.types.WindowManager.asset_path_dummy`. ^rst-3ec33a66526d05ca

**Source**
The full path of the blend-file that contains the asset.

Reference anchor: `bpy.ops.asset.open_containing_blend_file`. ^rst-ce0e812c449d1843

**Open Blend File**
Opens the blend-file that contains the asset in a new Blender instance.
When this instance is closed, the Asset Browser will be automatically refreshed.

Reference anchor: `bpy.types.AssetMetaData.license`. ^rst-e1d4b78ac4fa02fa

**License**
Optional name of the license under which this asset is distributed.
Not used by Blender itself.

Reference anchor: `bpy.types.AssetMetaData.copyright`. ^rst-909216d667a8fbd7

**Copyright**
Optional copyright notice. Not used by Blender itself.

Reference anchor: `bpy.types.AssetMetaData.description`. ^rst-0d59a028a43801fe

**Description**
Optional asset description. Not used by Blender itself.

Reference anchor: `bpy.types.AssetMetaData.author`. ^rst-332540d01d5b56be

**Author**
Optional field for the asset author. Not used by Blender itself.

#### Preview

Section anchor. ^rst-caf8b19a9fe743e5

Shows the preview image of the asset. See [asset-previews](asset_browser.md#^rst-3a61265f03bde801).

Reference anchor: `bpy.ops.ed.lib_id_load_custom_preview`. ^rst-b175d38e51d76b58

**Load Custom Preview**
Opens a File Browser where you can select a new image for the asset preview.

Reference anchor: `bpy.ops.ed.lib_id_generate_preview`. ^rst-c36bce4b23f9706a

**Generate Preview**
Autogenerate a new preview for the asset.

**Preview**
Menu of additional preview operators.

Reference anchor: `bpy.ops.ed.lib_id_generate_preview_from_object`. ^rst-91886cc7db017b15

**Render Active Object**
Generates a preview based on the 3D Viewport's [Active](../glossary/index.md#^rst-ba5d4c21c3e5957a) object.
This is useful for node groups,
which cannot automatically generate their own preview.

Reference anchor: `bpy.ops.ed.lib_id_remove_preview`. ^rst-0f6ce087a23fcda3

**Remove Preview**
Remove the preview of the asset.

Reference anchor: `bpy.ops.asset.screenshot_preview`. ^rst-0b46f201437c346c

**Capture Screenshot Preview**
Drag-select a rectangle over an area of Blender to capture it as the preview
image of the asset. See [screenshot-preview](asset_browser.md#^rst-ebc855f3be175810).

Reference anchor: `bpy.ops.asset.tag_add`. ^rst-26ab5224a76cd07d

Reference anchor: `bpy.ops.asset.tag_remove`. ^rst-74e8fd519811d8da

Reference anchor: `bpy.types.AssetMetaData.active_tag`. ^rst-01ee4f37c8fef48e

#### Tags

Section anchor. ^rst-143b2581f0a7b13e

Panel for viewing and editing asset tags.
These do not have any meaning to Blender and can be chosen freely.
When using the search field to filter the assets, the assets whose tags (partially) match
the search term will also be shown.

**Note**
Depending on the current mode of the object and the selected asset types, more panels may be shown.
For example, see [Pose Library](../animation/armatures/posing/editing/pose_library.md).

#### Import

Section anchor. ^rst-8be299cf4a066912

Reference anchor: `bpy.types.AssetMetaData.use_preferred_import_method`. ^rst-5b9ef0bdd3eefa51

**Preferred Method**
Uses the asset's preferred import method when
[Follow Asset or Preferences](asset_browser.md#^rst-1dc18807733a0839)
is selected in the Asset Browser.

This allows assets to specify the import method that best suits their
intended use. For example, a base mesh for sculpting can specify that it
should always be appended so it is immediately editable after import.

Reference anchor: `assets-using`. ^rst-cbb2a0e90eb5dbb0

## Using Assets

Section anchor. ^rst-193d4bfdcdf1fd8b

As a general rule, **an asset can be used by dragging it from the Asset Browser to the desired location**.
Objects and worlds can be dragged from the Asset Browser into the scene.
Materials can be dragged onto the object that should use them.
Geometry nodes can also be dragged onto objects to add a [Geometry Nodes Modifier](../modeling/modifiers/geometry_nodes.md).
The use of pose assets is different, and is described in [Pose Library](../animation/armatures/posing/editing/pose_library.md).

When you drag a collection, it will be added as an
[instance](../scene_layout/object/properties/instancing/collection.md) -- that is, a single object representing
the entire collection, meaning the contents aren't visible in the [Outliner](outliner/introduction.md)
and can't be edited. You can change this in the following ways:

- Use [bpy.ops.object.duplicates_make_real](../scene_layout/object/editing/apply.md#^rst-55e536f5631b870a) to replace the object by the collection contents.
- Alternatively: delete the object, find the collection in the Outliner's *Blender File*
[bpy.types.SpaceOutliner.display_mode](outliner/interface.md#^rst-8a5a5901ee0111d4), and click **Link to Scene** in its context menu.

There are several things that can happen when an asset is used,
depending on the [Import Method](asset_browser.md#^rst-1dc18807733a0839).

Note that all regular Blender operations are available after the asset has been added to the current file.
For example, you could choose to link an object to the scene; this will also link its mesh and its materials.
Then you can make the object itself local
(**Object → Relations → Make Local... → Selected Objects**),
while keeping the mesh and materials linked to the asset files. This will result in a local,
and thus editable, object, and keep the mesh and materials automatically up to date with
any changes in the asset library.

Reference anchor: `asset-previews`. ^rst-3a61265f03bde801

## Asset Previews

Section anchor. ^rst-e3f98e02e7fe959c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset-browser-preview-panel.png).
> Figure option: :align: right
Preview panel in the Asset Browser.

Preview images are typically generated automatically when you [mark a data-block as an asset](../files/asset_libraries/introduction.md#^rst-5b57c2a153c23372). Objects are captured from their local -Y axis, while collections are captured from the global
-Y axis (as these don't have a local axis).

If the auto-generated preview image isn't sufficient, you can replace it by a custom one.

For previews of pose assets, see [poselib-preview-images](../animation/armatures/posing/editing/pose_library.md#^rst-6db8c599fe5a8bac).

Reference anchor: `screenshot-preview`. ^rst-ebc855f3be175810

### Screenshot Capture for Previews

Section anchor. ^rst-7dff2e40878f68de

In case a specific preview is needed, a fast way to create it is with a screenshot.
The operator to do so is located under the Preview popover, see [bpy.ops.asset.screenshot_preview](asset_browser.md#^rst-0b46f201437c346c).
It is only possible to take screenshots for editable assets,
so assets in the [Current File](../files/asset_libraries/introduction.md#^rst-3b1d67182ccd250b)
and [Asset System Files](../files/asset_libraries/introduction.md#^rst-388612fbfefcfb2e).

Once started, you can click and drag a rectangular area over any part of Blender to capture a preview image.
During dragging it is possible to move the whole capture area or to unlock the aspect ratio.
See the shortcut help in the status bar for information on which keys to press.

On a re-run of the operator, the previously captured area will be remembered.
Simply clicking allows you to easily take the same screenshot again.

**Note**
Selecting an area that is completely within a single 3D viewport will actually do a background
render of that section. This allows the background to be transparent, but also means that UI
elements *can not* be captured.

Reference anchor: `asset-bundles`. ^rst-38179da9d5cbcc71

## Asset Bundles

Section anchor. ^rst-03da85ebdf1427ff

*Asset bundles* are blend-files that do not reference any other file,
and whose name ends in `_bundle.blend`. Any textures and other external
files need to be [packed](../files/blend/packed_data.md) into the current blend-file.

Asset bundles can be copied to an asset library via the [Asset Browser](asset_browser.md#^rst-5b04ce40e490754d):

- Open the asset bundle blend-file.
- Switch its Asset Browser to *Current File* (if it's not set to that already).
- Click on *Copy Bundle to Asset Library*.
- Choose the asset library to copy it to.
- A File Browser will open at the root folder of the selected asset library.
Choose the desired location of the blend-file, and click the *Copy to Asset Library* button.
- The blend-file will be saved at the chosen location, and any [catalogs](../files/asset_libraries/catalogs.md) of
the asset bundle will be merged into the target asset library.

**Note**
Both the word "asset" and the word "bundle" are commonly used,
and not necessarily with the same meaning as described here.
Not everything that's presented as an "asset bundle" will have
the *Copy to Asset Library* functionality available; for that,
the bundle file needs to adhere to the definition above.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/asset_browser.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/asset_browser.html)
