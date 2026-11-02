---
title: "Manage Brushes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/brush/brush_management.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/brush_management.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/brush_management.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Manage Brushes

Section anchor. ^rst-b110efe939f36aec

Brush assets are stored in [asset libraries](../../files/asset_libraries/introduction.md) to make them accessible from
any Blender session. There are two ways of managing brush assets:

- Using [asset operators](brush_management.md#^rst-358d734c4489d0f8): Create and update brush assets
using utility operators from any Blender file. Storage is managed by Blender. Convenient for
simple "on the fly" management of personal brush
asset libraries.
- Using [manual storage](brush_management.md#^rst-6d2902423fbc09e7): Create and update brush assets by opening
blend files within asset libraries, and managing brush asset data-blocks in there. Useful for
careful curation of asset libraries, especially to prepare them for sharing with others.

Reference anchor: `brush-management-utility-operators`. ^rst-358d734c4489d0f8

## Asset Operators

Section anchor. ^rst-da4cfcb966286618

Brushes can be managed through a few operators that let Blender handle the act of saving and
updating the brushes in asset libraries for you. Assets managed this way will be saved in special
[asset system files](../../files/asset_libraries/introduction.md#^rst-388612fbfefcfb2e) using a `.asset.blend` file extension.

**Note**
Note that only brush assets created via [Duplicate Asset](brush_management.md#^rst-fdf4cd33b3d375ec)
can be edited further using these asset operators. For others, these operations will be grayed
out, and [manual management](brush_management.md#^rst-6d2902423fbc09e7) is necessary.

Brushes from the *Essentials* asset library cannot be edited.

**UI reference**
:Mode:      All Paint Modes
:Panel:     **Sidebar → Tool → Brush Asset**
**Properties → Tool → Brush Asset**
- :Menu:      **Asset Shelf → Context Menu**

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_brush-management_asset-operators.png).
> Figure option: :align: right
> Figure option: :width: 300
Brush Asset panel in the Sidebar showing asset operators.

Reference anchor: `bpy.ops.brush.asset_save_as`. ^rst-fdf4cd33b3d375ec

**[icon omitted: duplicate] Duplicate Asset...**
Creates a copy of the currently active brush as asset, and activates it. A popup is spawned to input some settings
to use:

**Name**
A custom name to use for the new brush.
**Library**
Choose an Asset Library to store the new brush asset in. The available asset libraries are configured
[in the Preferences](../../editors/preferences/asset_libraries.md#^rst-4441497e40475424).
**Catalog**
Choose an [Asset Catalog](../../files/asset_libraries/catalogs.md) to assign the brush asset to. Entering a
non-existent name/path will create a new catalog accordingly.

**Delete Asset**
Permanently remove this brush asset from the Asset Library it is stored in. This cannot be undone, so a popup will
ask for confirmation.
**Edit Metadata...**
Spawns a popup to change some of the available [asset metadata](../../editors/asset_browser.md#^rst-ac77e22850432d4e) fields:

**Catalog**
Choose an [Asset Catalog](../../files/asset_libraries/catalogs.md) to assign the brush asset to. Entering a
non-existent name/path will create a new catalog accordingly.
**Author**
See [Asset Author](../../editors/asset_browser.md#^rst-0d59a028a43801fe).
**Description**
See [Asset Description](../../editors/asset_browser.md#^rst-0d59a028a43801fe).
**Edit Preview Image...**
Opens a window with the File Browser to select an image for the asset preview.
**Save Changes to Asset**
Saves any changes made to the active brush to the asset library.
**Revert to Asset**
Discards any unsaved changes made to the brush asset.

Reference anchor: `brush-management-manual`. ^rst-6d2902423fbc09e7

## Manual Storage

Section anchor. ^rst-6aab0a64a307e2df

**See also**
[asset-life-cycle](../../files/asset_libraries/introduction.md#^rst-855997361a7aeef9)
Complete description of the manual asset create, edit, share and use workflow.

It is also possible to manually manage brushes in blend-files like any other asset data-block. By
marking brushes as assets and saving the file in an asset library, they become available from any
Blender session. This gives full control over how assets are stored, and is particularly useful for
curating asset libraries that can be shared with others.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_brush-management_mark-as-asset.png).
> Figure option: :align: right
> Figure option: :width: 350
The *Mark as Asset* operator used on a brush in the Outliner.

Brushes can be imported as normal data-blocks from other files (including from `.asset.blend` files
from an asset library) through [appending](../../files/linked_libraries/link_append.md#^rst-a5277b81c7a4721a). In the
[Blender File](../../editors/outliner/interface.md#^rst-8ef37241463bbe89) mode of the Outliner, the brush will be listed
under *Brushes*. Right-click the brush and select *Mark as Asset*. By saving the file inside of
an asset library directory, the asset becomes available from all Blender sessions. If necessary,
configure an asset library directory in the Preferences.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/brush/brush_management.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/brush/brush_management.html)
