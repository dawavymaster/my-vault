---
title: "Asset Catalogs"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/asset_libraries/catalogs.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Asset Catalogs

Section anchor. ^rst-b90f99ac453393ed

Asset Catalogs help you to organize your assets. They look a little bit like file directories,
but they are completely independent of the location of your blend-files.
Assign each asset in a blend-file to its own catalog, or have one big catalog
with all the assets of all the blend-files combined. It's all up to you.

Similar to [Collections](../../scene_layout/collections/collections.md), catalogs can be nested
i.e. you can have a main catalog that contains several nested catalogs.
For example, this allows you to have a catalog of assets for "Furniture"
with sub-catalogs of "Tables", "Chairs", "Lamps", etc...

For more technical information,
see [Asset Catalogs on the Blender Developer Documentation ](https://developer.blender.org/docs/features/asset_system/backend/asset_catalogs/).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset-browser-catalogs.png).
> Figure option: :width: 640px
> Figure option: :figclass: only-light
Example file system and catalog structures.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset-browser-catalogs_dark.png).
> Figure option: :width: 640px
> Figure option: :figclass: only-dark
Example file system and catalog structures.

## The Home Location of Assets

Section anchor. ^rst-68167bf6cc009d4a

There can be as many catalogs as you want, but **an asset can be assigned to a single catalog** at a time.
This is similar to a file system, where a file is only in one directory
(ignoring advanced things like symbolic links).

Catalogs themselves can be nested and moved by dragging and dropping.
Moving a catalog will not modify the assets it contains; they will simply move along
to the new location of the catalog.

Selecting a catalog in the Asset Browser will show all assets in that catalog and in child catalogs.
So, in the preceding example, selecting [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst) will also show assets from
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst) and [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst).

## Using Catalogs to Extend Menus

Section anchor. ^rst-e1e72dfd97d7ab70

Some menus in Blender can be extended using assets. For example, the *Add Modifier* menu, or the *Add* menus
in the Geometry Nodes Editor and Compositor. The catalog hierarchy will be used to define which submenu the
assets will go to.

So a compositing asset placed in a **My Compositor Assets → Effects** catalog hierarchy means
the asset will show up under **My Compositor Assets → Effects** in the *Add* menu of the
Compositor, for example.

**Tip**
Contents of top-level catalogs named "Geometry Nodes" or "Compositing" will be placed into the
corresponding menus directly, skipping this top-level sub-menu. For example, geometry nodes assets stored
in a  **Geometry Nodes → Generate** catalog will be displayed under *Generate* in the
*Add Modifier* menu, or the Geometry Node Editor's *Add* menu.

Assets directly placed inside *Compositing* or *Geometry Nodes* catalogs will show up under
*Unassigned* in the menus.

Reference anchor: `bpy.ops.asset.catalog_new`. ^rst-ede0656129546ad2

## Creating Catalogs

Section anchor. ^rst-4d26602844746cad

New catalogs can be created in the [Asset Browser](../../editors/asset_browser.md)
through **Header → Catalog → New Asset Catalog**.
Once the catalog is created you can double **LMB** on its name in the
*Source List* region of the editor to give the catalog a more descriptive name.
Catalogs can also be created in this region by clicking the plus icon found at the top of the [ui-tree-view](../../interface/controls/templates/tree_view.md#^rst-b663a8f3cd5bcbb1).

## Assigning an Asset

Section anchor. ^rst-1b19b9af10218ac0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset_browser-assign_catalog.png).
Assigning a selection of "Scale material" assets to a catalog.

To assign assets to a catalog, just select and drag the assets on top of the catalog.

**Tip**
You can assign an asset to the "Unassigned" catalog,
this will remove it from any existing catalogs.

Reference anchor: `bpy.ops.asset.catalogs_save`. ^rst-7d4a3038a0db4e21

## Saving Catalogs

Section anchor. ^rst-eb313a96f2bc6525

Saving catalogs makes any edits to any catalogs permanent by writing the current set up to the asset library.
Catalogs can be saved in the [Asset Browser](../../editors/asset_browser.md)
through **Header → Catalog → Save Asset Catalog**.
Once the catalog is created you can double **LMB** on its name
Catalogs can also be saved in the *Source List* region of the editor
by clicking the save icon found at the top of the [ui-tree-view](../../interface/controls/templates/tree_view.md#^rst-b663a8f3cd5bcbb1).

## Components of a Catalog

Section anchor. ^rst-97dfb57c4cce644a

Each catalog consists of a *catalog path*, a *UUID*, and a *simple name*.
Normally you would only deal with the catalog path; the rest is for internal Blender
use and/or for emergency situations.

### Catalog Path

Section anchor. ^rst-d29dc35316586518

The path of a catalog determines where in the catalog hierarchy the catalog is shown.
Examples are [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst),
which would result in the following catalog tree.
The highlighted catalog has path [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset-catalog-tree.png).
> Figure option: :width: 257px
Example tree of asset catalogs.

### UUID

Section anchor. ^rst-7952ff60e9f55a1c

Each catalog has a [UUID ](https://en.wikipedia.org/wiki/Universally_unique_identifier),
which is normally hidden from the user interface
(enable Developer Extras and the experimental Asset Debug Info option to see them).
This is what is stored in the asset, and what determines the "identity" of the catalog.
As a result, a catalog can be renamed or moved around (i.e. you can change its path),
and all assets that are contained in it will move along with it.
This only requires a change to the catalog itself, and not to any asset blend-file.

### Simple Name

Section anchor. ^rst-5555be428192cde3

Each catalog has an optional *simple name*. This name is stored along with the UUID in each asset.
The purpose is to make it possible for humans to recognize the catalog the asset was assigned to,
even when the *catalog definition file* (see below) is lost.

Like the UUID, the simple name is normally hidden from the user interface.
Enable Developer Extras in the interface preferences to make it visible in the Asset Browser.

Reference anchor: `asset-catalog-definition-file`. ^rst-ddd7cba539d90d6e

## Catalog Definition Files

Section anchor. ^rst-d66bf295a86985d5

Asset catalogs are stored in Catalog Definition Files (CDFs). Blender 3.0 supports a single CDF per asset library.
It is stored in `blender_assets.cats.txt` in the root directory of the asset library. If the file does not exist,
Blender will create it when the catalogs are saved. When catalogs are changed, Blender updates that file, but also
creates a backup of the previous state to a file named `blender_assets.cats.txt~`.

### Which File to Write To

Section anchor. ^rst-5edaa0356096e89f

Asset catalogs can be saved independently of the blend-file; the catalog editor has its own "Save" button.

### Format

Section anchor. ^rst-8e8d11c3109951d2

Catalog Definition Files (CDFs) are relatively simple text files, encoded in UTF-8.
Each CDF consists of a version indicator, and a line of text per catalog.
Each catalog line is colon-separated, of the form [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst).

### Example

Section anchor. ^rst-025d900b9aad1c49

This is an example of a valid catalog definition file:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst#L184).

### Valid Catalog Paths

Section anchor. ^rst-865791a513963916

Catalog paths follow the following rules:

- All paths are absolute; there is no difference between [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst) and [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst).
- Only `/` as separator (no `\`; think less filesystem path and more URL).
- Not empty (it's required for a valid catalog).
- No empty components (so not `a//b`; [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst) is fine).
- Invalid characters: `:`, `\`.
- Paths are always interpreted as UTF-8.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/catalogs.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/asset_libraries/catalogs.html)
