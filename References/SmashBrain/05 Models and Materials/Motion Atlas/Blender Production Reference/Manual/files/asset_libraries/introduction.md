---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/asset_libraries/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-8c2052feef70bd4b

This section describes Blender's asset library system.

**See also**
[Asset Browser](../../editors/asset_browser.md)
The main interface for organizing and using assets.
**[Asset Catalogs](catalogs.md)**
For organizing assets.
**[Pose Library](../../animation/armatures/posing/editing/pose_library.md)**
Built on top of the Asset Browser.

Reference anchor: `what-is-asset`. ^rst-86609f8b6f9cbc5c

## What is an Asset?

Section anchor. ^rst-4e5c5e4bf5207b0a

**An asset is a data-block with meaning**.

A blend-file is a database with multiple [Data-Blocks](../data_blocks.md): objects, textures, materials,
etc. When planning to re-use or share these, the data needs a meaning. What is this? What is this for?
**Assets are curated data-blocks that are meant for easy reuse**.

**Note**
The general term "asset" often also refers to other file types, such as images, sounds, video files, etc.
These are currently not supported as asset in Blender.

For more info, see [asset-libraries-future-development](introduction.md#^rst-8a7f4d78cd5d7f07).

Reference anchor: `what-is-asset-library`. ^rst-da544a4e72758b28

## What is an Asset Library?

Section anchor. ^rst-2916623b330530e9

An asset library is a collection of Blender assets that is registered in the Preferences as an asset library.

Asset libraries may be stored locally as directories containing blend-files
or hosted online and downloaded on demand.

Registering it means that you give the library a name (like "Sprite Fright")
and the location on drive (like [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/introduction.rst)).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset_browser-asset_library_preferences.png).
Name and Location of asset libraries in the Preferences.

Once registered, you can select the asset library in the Asset Browser.
All the blend-files in the asset library will be scanned for assets,
and all those assets will be shown in the Asset Browser.

**Note**
Loading an asset library for the first time may take a while, but the next time it is loaded should be
significantly faster. Blender generates an index of all assets contained inside an asset library,
and keeps it up-to-date as files are modified within it. The indices are stored in the [local-cache-dir](../../advanced/blender_directory_layout.md#^rst-b175bf411514da62).

The blend-files can be directly in the top-level directory of the asset library, or in any subdirectory.
The on-drive organization of asset libraries is all up to you. Regardless of which blend-file contains the assets,
each asset can be assigned a **catalog**. For more info about how to organize your assets
this way, see [Asset Catalogs](catalogs.md).

## Online Asset Libraries

Section anchor. ^rst-154bcc60489e68c4

In addition to directories stored on a local drive, Blender also supports
online asset libraries.

Online asset libraries provide assets that are downloaded on demand and
cached locally. Once downloaded, assets behave the same as assets from a
local library, subject to the selected [Import Method](../../editors/preferences/asset_libraries.md#^rst-a487cdb087c8f418).

Unlike local asset libraries, online libraries are identified by a URL
instead of a directory path and do not require manually managing asset files on disk.

**Note**
Downloading assets from online libraries requires
[Online Access](../../editors/preferences/system.md#^rst-e177e3b50a093412)
to be enabled in the Preferences.

### Caching

Section anchor. ^rst-071df82a2f443aa0

Downloaded assets are stored in Blender's local cache so they only need
to be downloaded once.

If an asset has already been downloaded, Blender will reuse the cached
copy instead of downloading it again.

See [local-cache-dir](../../advanced/blender_directory_layout.md#^rst-b175bf411514da62) for more information about the cache location.

**Tip**
Downloading can be canceled by clicking the *Downloading Asset(s)*
button in the [Status Bar](../../interface/window_system/status_bar.md).

### Limitations

Section anchor. ^rst-58d22cef84d8a50b

Online asset libraries have a few differences compared to local libraries:

- Assets cannot be [linked](../linked_libraries/link_append.md#^rst-096b86673d3d53f4) directly and must instead
be appended or packed.
- The library contents depend on the availability of the remote server.
- An internet connection is required to download assets that are not already cached locally.

Reference anchor: `asset-types`. ^rst-077d9b7bdabd978f

## Asset Types

Section anchor. ^rst-dd9491a2126a62ea

Assets can be broadly divided into two types: **primitive** and **preset** assets.
Which is which depends on the [Data-Blocks](../data_blocks.md) type.

Primitive assets are data-blocks that are either **linked or appended** to the current file.
Examples are objects, materials, and worlds. These can be dragged from the Asset Browser into
the scene (objects and worlds), or onto existing objects (materials).

Preset assets are data-blocks that are loaded and then **applied** to something or **activated**.
An example is a pose asset. When applying the pose, the data-block is loaded from its blend-file,
and then the pose is applied to the active armature. Brush assets are an example of an asset type
that is activated. They get loaded into the current file and activated for painting or sculpting,
but don't get saved in the file.

In the future, the asset type definition will be expanded;
see [asset-libraries-future-development](introduction.md#^rst-8a7f4d78cd5d7f07) for more info.

### Supported Assets

Section anchor. ^rst-8d4aa30d6ae0785f

**Table — structured rows**
Table option: :header-rows: 1
Table option: :class: valign
Table option: :widths: 15 15 70
**Row 1**
**Column 1:**
Asset
**Column 2:**
Type
**Column 3:**
Description

**Row 2**
**Column 1:**
Material
**Column 2:**
Primitive
**Column 3:**
A [Material](../../render/materials/index.md) data-block that can be applied to objects.
When dragged onto an object, it replaces the material slot.

**Row 3**
**Column 1:**
Collection
**Column 2:**
Primitive
**Column 3:**
A [Collection](../../scene_layout/collections/index.md) is a group of objects that
can be linked or appended into a scene. Collections maintain their internal hierarchy
and can be instanced or used for modular scene composition.

**Row 4**
**Column 1:**
Object
**Column 2:**
Primitive
**Column 3:**
A standard [Object](../../scene_layout/object/index.md) asset that can be dragged into the scene.
It may contain mesh, curve, light, or other data.

**Row 5**
**Column 1:**
Brush
**Column 2:**
Preset
**Column 3:**
A [Brush](../../sculpt_paint/brush/index.md) asset used for sculpting, texture painting, or vertex painting.
When activated, it becomes the current brush but is not stored permanently in the file.

**Row 6**
**Column 1:**
Node Group
**Column 2:**
Primitive
**Column 3:**
A [Node Group](../../interface/controls/nodes/groups.md) asset that can be dragged into compatible node editors
such as Geometry Nodes, Shader Editor, or Compositor. Acts as a reusable building block of node logic.

**Row 7**
**Column 1:**
World
**Column 2:**
Primitive
**Column 3:**
A [World](../../render/lights/world.md) asset defining ambient lighting and background.
When dragged into the viewport, it replaces the current world. It can also be appended as a data-block.

**Row 8**
**Column 1:**
Scene
**Column 2:**
Primitive
**Column 3:**
A full [Scene](../../scene_layout/scene/index.md) asset, including its cameras, lights, and linked objects.

* Scenes generate previews by rendering the active camera view in Solid mode.
This requires the scene to have an active camera.
* Dragging a scene asset into a window (except the Asset Browser itself)
imports or links the scene and makes it the active scene in that window.

**Row 9**
**Column 1:**
Pose Action
**Column 2:**
Preset
**Column 3:**
A [Pose Asset](../../animation/armatures/posing/editing/pose_library.md) based on an Action data-block.
Applying it loads the pose data and applies it to the selected or active armature, updating bone transforms
without permanently modifying the source action.

Reference anchor: `asset-library-current-file`. ^rst-3b1d67182ccd250b

## The Current File Asset Library

Section anchor. ^rst-6c5be0c9f43ebe42

To help with the management of assets in the current blend-file, you can set the Asset Browser
to show the **Current File asset library**. This always shows the assets in the current file,
even when the current file is not saved in an asset library.
This also makes it possible to create assets and use them in the same file,
for small single-file projects.

When the current blend-file is part of an asset library, you can also see its assets in that library, of course.
The assets that are in the current file are marked with an icon; only those are editable.

Reference anchor: `asset-life-cycle`. ^rst-855997361a7aeef9

## Life Cycle of an Asset

Section anchor. ^rst-0cefc33579624f87

This section describes how to create, edit, share, and use assets.

Reference anchor: `asset-create`. ^rst-feed2787b804a17f

Reference anchor: `bpy.ops.asset.mark`. ^rst-5b57c2a153c23372

### Creating an Asset

Section anchor. ^rst-b231162cd3476956

To create an asset, first create the thing you want to turn into an asset.
That is, create the object, material, world, or pose your character.
The next step depends on the type of asset (see [asset-types](introduction.md#^rst-077d9b7bdabd978f) above).

For primitive assets, use the **Mark as Asset** operator. It can be found in
the data-block selector, in the Outliner, and for objects in the 3D Viewport Object menu.
When using *Mark as Asset*, an automatic preview is generated.
If you want, you can also change or replace this with an image of your own choosing;
use the folder button next to the preview image in the Asset Details region of the Asset Browser.

For preset assets, there will be a dedicated button for the different asset types. For example for
poses there is a **Create Pose Asset** button in the Action editor. Brush assets are created by
using **Duplicate Asset** from existing brush assets.

After creating the asset, make sure the current blend-file is saved in your asset library.
Blender does not copy the asset into the asset library for you.

Reference anchor: `asset-edit`. ^rst-bceb2b281737136a

### Editing Assets

Section anchor. ^rst-c15e901e5d938b74

Since assets are regular data-blocks, with just a little bit of metadata attached,
they can be edited like any other Blender data.
Just open the file and edit the object, material, world, etc.

For poses assets, this is also possible. With the pose library file open,
just click the **Assign Action** button to assign the pose action to the currently selected armature.
Then you can use all of the animation tooling to edit the pose, remove or add keys, etc.

Editing asset metadata can be done via the [Asset Browser](../../editors/asset_browser.md#^rst-ac77e22850432d4e).

### Sharing Assets

Section anchor. ^rst-e17e32565967e76c

Because assets are simply stored in blend-files, they can be shared by sharing their blend-file.
Be sure to include the [Asset Catalog Definition File](catalogs.md#^rst-ddd7cba539d90d6e) as well.

There is currently no functionality to extract selected assets and save them
(together with their catalog definitions) into a different blend-file.
This could be implemented as an add-on.

### Using Assets

Section anchor. ^rst-9624a7ec2bde4e55

Assets can be used from the [Asset Browser](../../editors/asset_browser.md).

The pose library extends this, and adds an Asset View to the 3D Viewport.
See [pose-library-from-viewport](../../animation/armatures/posing/editing/pose_library.md#^rst-531bed049de29398).

Reference anchor: `bpy.ops.asset.clear`. ^rst-038c5b30d765006a

Reference anchor: `assets-clear-set-fake-user`. ^rst-0bd9e1ada3e52cb9

### Removing Assets

Section anchor. ^rst-3fa3e56361926212

Asset metadata can be erased by the *Clear Asset* operator.
This operator is available in data-block selectors, the Asset Browser,
and for objects in the 3D Viewport menu.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset_browser-clear-asset.png).
*Clear Asset* in the Asset Browser.

**Clear Asset**
Removes the asset metadata (catalog, description, author, tags), effectively turning an asset into
a regular data-block. As such, the same removal rules apply as with other data-blocks. For example,
if a mesh object is still placed in the scene, *Clear Asset* will not remove it from the scene.
See [data-system-datablock-life-time](../data_blocks.md#^rst-bbc46348d8ca983c). The preview will be kept inside the data-block
and not be removed.

**Clear Asset (Set Fake User)**
Performs the same operation as *Clear Asset*, and then marks the data-block
as [protected](../data_blocks.md#^rst-352fc6324e1ad566).
This makes it possible to no longer have the data-block marked as asset,
and still be sure it is not lost when saving the blend-file.

Reference anchor: `assets-bundled`. ^rst-f8cffa66008b3464

## Bundled Assets

Section anchor. ^rst-b4ce70779ab01a6d

Blender includes many assets out of the box, these are contained in the "Essentials" library.

Included in this library are:

- [Hair node groups](../../modeling/geometry_nodes/hair/index.md)
- [Smooth By Angle Node Group](../../modeling/geometry_nodes/normals/smooth_by_angle.md)
- Brushes:

- [Mesh Sculpt](../../sculpt_paint/sculpting/brushes/index.md)
- [Curve Sculpt](../../sculpt_paint/curves_sculpting/brushes/index.md)
- [Texture Paint](../../sculpt_paint/texture_paint/brushes.md)
- [Vertex Paint](../../sculpt_paint/vertex_paint/brushes.md)
- [Weight Paint](../../sculpt_paint/weight_paint/brushes.md)

Reference anchor: `asset-system-files`. ^rst-388612fbfefcfb2e

## Asset System Files (`.asset.blend` Extension)

Section anchor. ^rst-7ee6e827a07b7866

Some types of assets can be edited without having to open a blend-file inside of an asset library.
Blender saves these assets to libraries in special files using the `.asset.blend` extension. They
are entirely managed by Blender's asset system, and only contain a single asset and its
dependencies.

It is still possible to save a normal file with the `.asset.blend` extension. This will then not
be treated as an asset system file, Blender knows the difference.

Asset system files have one more special characteristic: You can open, but not save them. The
[Save As](../blend/open_save.md#^rst-9654da31086f6b86) operator can still be used to create a new file from
them, which will then be just a normal blend-file. Thus contained assets cannot be edited without
opening the file itself. Blender shows some clear warnings to communicate that asset system files
cannot be changed and saved the normal way.

The reason these files are special is that the asset system might need to regenerate them. Any
additional changes done by the user might be lost then. To prevent this data-loss, these files are
protected from user modifications.

Currently, only brush assets support this feature.

Reference anchor: `asset-libraries-design-limitations`. ^rst-8cd56ba73eb14667

## Design Limitations

Section anchor. ^rst-ba8b43afcd5b86bc

Blender is **not allowed to write to other blend-files** than the one you have currently open, or
the special `.asset.blend` files explained above. This means that to edit an asset, you have to
open its blend-file. Fortunately this is only a single click away, both in the Source List region of the Asset Browser
and in the asset context menu.

Reference anchor: `asset-libraries-future-development`. ^rst-8a7f4d78cd5d7f07

## Future Development

Section anchor. ^rst-6106581152ccbd77

This section describes interesting avenues for further development.
Even though it is not an exhaustive list, it might help to better understand
the current functionality of Blender's Asset Browser.

### Non-Data-Block Assets

Section anchor. ^rst-7142725ea648c386

Non-Blender assets, such as image or audio files, will likely be supported in a future version.
For such files, asset metadata is then stored in XMP sidecar files, similar to what other software is also doing.
Importers (USD, glTF, FBX, ...) could add support for their file types as assets this way too.
Furthermore, it should become possible to enrich an asset with a Python script,
which can then provide code to be run when the asset is used.

### Cross Blend-File Editing

Section anchor. ^rst-40383e3ef9bb6760

As described above, Blender itself is not allowed to write to other blend-files
than the currently open one. This rule helps to limit complexities; for example,
it is hard to reliably implement an undo system when manipulating other files.
The rule does get in the way of mass-updating assets when they are stored in various blend-files.

Since there is already tooling that can manipulate blend-files outside of Blender itself
(see [Blender Asset Tracer ](https://projects.blender.org/blender/blender-asset-tracer)),
it's possible to also create an external tool for doing such edits across blend-files.
Such a tool might even be implemented via Blender's application templates system,
or as an add-on; the rule above applies to Blender itself, not to its add-ons.

Reference anchor: `asset-pushing`. ^rst-1ab2192f89c500fb

### Asset Pushing

Section anchor. ^rst-2ed0df31d454573b

**Note**
The introduction of Brush assets in Blender 4.3 includes support for an asset pushing concept as
described here. This might be brought to more asset types in future.

Asset **pushing** is a way of getting assets into the asset library, where you are working on a file
and want to copy the asset from that file into the library. This is a concept that appears deceptively simple.
In certain cases it is actually simple, but often enough it gets quite complex. For example,
when you want to push an object into an external asset library, should that also copy the materials?
What about the texture images referenced by those materials?
What about objects referenced by custom properties, constraints, or modifiers?
And in which files would they have to go?
Do they all go into one big `assets.blend`, individual blend-files,
or into a directory per asset type? Blender should not be making such decisions for you.

For specific cases, these things are all solvable. For this reason the pose library has been created as
an add-on which is enabled by default. Studios with specific needs can disable the add-on
and implement their own functionality; the building blocks are all in Blender's core,
and thus do not need to be copied for this. Furthermore, add-ons can write to other blend-files,
so they could make the decisions for users.

Asset pushing is desirable. Because of the questions above, it is unknown how to
implement this well, in a way that still allows artists control over their assets.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/asset_libraries/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/asset_libraries/introduction.html)
