---
title: "Link & Append"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/linked_libraries/link_append.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/linked_libraries/link_append.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/linked_libraries/link_append.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Link & Append

Section anchor. ^rst-a4f3ea0d96842e46

These functions help you reuse objects, materials and other [data-blocks](../data_blocks.md)
from another blend-file.
You can build libraries of common content and share them across multiple referencing files.

**Tip**
Instead of using the menu, you can also Link/Append blend-files by dragging and dropping them
into the Blender window.

**Note**
It's not possible to Link or Append data from [much newer blend-files](../blend/compatibility.md).

Reference anchor: `bpy.ops.wm.link`. ^rst-096b86673d3d53f4

## Link

Section anchor. ^rst-5471390cb096df72

**UI reference**
:Editor:    Topbar
:Mode:      All modes except Edit Mode
:Menu:      **File → Link...**
*Link* creates a reference to data in a source file such that changes made there will be
reflected in the current file the next time it is reloaded.
In the [File Browser](../../editors/file_browser.md), navigate to the external source blend-file
and select the data-blocks you want to reuse.

Linked data-blocks are indicated with a chain icon in the [Outliner](../../editors/outliner/introduction.md).
They're also listed in the Outliner's *Blender File* [bpy.types.SpaceOutliner.display_mode](../../editors/outliner/interface.md#^rst-8a5a5901ee0111d4),
along with the path of the blend-file they originate from.

Linked data-blocks are initially not editable. This even includes the location/rotation/scale
of linked objects, which are locked to the transformation they have in the source file.
There are ways around this, however:

- If you link a collection with *Instance Collections* enabled or some
[object data](../../scene_layout/object/introduction.md) with
*Instance Object Data* enabled, the collection/object data will be referenced through
an object created inside the current blend-file, which *can* be transformed.
(This new object will be created at the [editors-3dview-3d_cursor](../../editors/3dview/3d_cursor.md#^rst-e589de44ed7fb782).)
- You can also do some level of editing/animating on linked (and thus normally locked)
data-blocks using [Library Overrides](library_overrides.md).

**Warning**
Since it is not editable, linked data cannot be [protected with the Fake User option](../data_blocks.md#^rst-352fc6324e1ad566). Adding a [custom property](../custom_properties.md) pointing to an
otherwise unused linked data-block (e.g. a Text block) is a good way to keep it referenced across saves and
reloads.

### Options

Section anchor. ^rst-956900fa59f3e935

These options are available in the right-hand panel of the File Browser.

**Relative Path**
Reference the external blend-file using a
[relative path](../blend/open_save.md#^rst-8b56efee114c5ecc) rather than an absolute one.
**Select**
Select the newly added objects.
**Active Collection**
When enabled, objects and collections will be added to the active collection of the active
[view layer](../../render/layers/introduction.md).
Otherwise, they will be added to a new "Linked Data" collection in the active view layer.
**Instance Collections**
When enabled, each linked collection will be added to the scene as an
[instance collection](../../scene_layout/object/properties/instancing/collection.md)
(that is, a single object that represents the entire collection).
You can add more such instances using **Add → Collection Instance**,
or replace an instance by the collection contents using [bpy.ops.object.duplicates_make_real](../../scene_layout/object/editing/apply.md#^rst-55e536f5631b870a).

When disabled, the collections will be added as-is so you can see their content in the
Outliner and create Library Overrides.
**Instance Object Data**
When enabled, an object will be created for each directly linked object data.
Otherwise, no object will be created and the object data will not be visible in
the scene until you create one yourself (e.g. by dragging the object data from the
Outliner into the 3D Viewport).

Reference anchor: `bpy.ops.wm.append`. ^rst-a5277b81c7a4721a

## Append

Section anchor. ^rst-9d2d1fc7c3bcdf1f

**UI reference**
:Editor:    Topbar
:Mode:      All modes except Edit Mode
:Menu:      **File → Append...**
*Append* copies data-blocks into your blend-file without keeping any reference to the original ones.
You can make further edits to your local copy of the data,
but changes in the external source file will not be reflected in the current one.

In the [File Browser](../../editors/file_browser.md),
navigate to the external source blend-file and select the data-blocks you want to reuse.

**Note**
Appending data you already have linked will add objects/collections to the scene,
but will keep them linked (and uneditable).

This is done so existing relationships with linked data remain intact.

### Options

Section anchor. ^rst-b8adb51d92549d32

These options are available in the right-hand panel of the File Browser.

**Select**
Select the newly added objects.
**Active Collection**
When enabled, objects and collections will be added to the active collection of the active
[view layer](../../render/layers/introduction.md).
Otherwise, they will be added to a new "Appended Data" collection in the active view layer.
**Instance Collections**
When enabled, each appended collection will be added to the scene as an
[instance collection](../../scene_layout/object/properties/instancing/collection.md)
(that is, a single object that represents the entire collection).
You can add more such instances using **Add → Collection Instance**,
or replace an instance by the collection contents using [bpy.ops.object.duplicates_make_real](../../scene_layout/object/editing/apply.md#^rst-55e536f5631b870a).

When disabled, the collections will be added as-is so you can see their content in the
Outliner.
**Instance Object Data**
When enabled, an object will be created for each directly appended object data.
Otherwise, no object will be created and the object data will not be visible in
the scene until you create one yourself (e.g. by dragging the object data from the
Outliner into the 3D Viewport).
**Fake User**
Marks the appended data-blocks as [Protected](../data_blocks.md#^rst-352fc6324e1ad566).
**Localize All**
Also copy all indirectly linked data, instead of maintaining the links.

Reference anchor: `bpy.ops.outliner.lib_operation`. ^rst-96c58e36d63c6f15

## Reload Library

Section anchor. ^rst-261f158316e181c7

**UI reference**
:Editor:    Outliner
:Menu:      **Context menu → Reload**
When the Outliner is in the *Blender File* [bpy.types.SpaceOutliner.display_mode](../../editors/outliner/interface.md#^rst-8a5a5901ee0111d4),
you can right-click a linked blend-file and choose *Reload* to immediately update
the current blend-file with the latest version of the linked data-blocks,
without having to reopen the file.

## Relocate Library

Section anchor. ^rst-9b0b3a07c5ab0e0c

**UI reference**
:Editor:    Outliner
:Menu:      **Context menu → Relocate**
When the Outliner is in the *Blender File* [bpy.types.SpaceOutliner.display_mode](../../editors/outliner/interface.md#^rst-8a5a5901ee0111d4),
a right-click on a library (a linked blend-file) will show the *Relocate* option.
It allows to replace it by a different file.
This can be used to either fix a broken linked library (e.g. because the file was moved
or renamed), or to switch to a variation of the same data in a different file.

### Broken Libraries

Section anchor. ^rst-6382f03c8c0c40cc

If Blender cannot find a library while loading a blend-file,
it will create placeholder data-blocks to replace missing linked ones.
That way, references to the missing data are not lost, and by relocating the missing library,
the lost data can be automatically restored.

## Relocate Linked ID

Section anchor. ^rst-dec0674aef0a0250

**UI reference**
:Editor:    Outliner
:Menu:      **Context menu → ID Data → Relocate**
A right-click a linked ID will show the *Relocate* option in the *ID Data* sub-menu. It allows to
relocate a directly linked ID by another one, from the same library or from a different one.
This can be used to either fix a broken linked data-block (e.g. because the ID was renamed),
or to switch to a variation of the same data.

**Note**
This operation is only available on data-blocks that are directly linked, and are not
a dependency of any other linked data.

Reference anchor: `bpy.ops.object.make_local`. ^rst-2d8b15f681a9ad8b

## Make Local

Section anchor. ^rst-87a6fb96eac3c066

**UI reference**
:Editor:    3D Viewport
:Mode:      Object Mode
:Menu:      **Object → Relations → Make Local...**
**UI reference**
:Editor:    Outliner
:Menu:      **Context menu → ID Data → Make Local**
Makes the selected or all external objects local to the current blend-file.
Links to the original library file will be lost,
but the data-blocks will become fully editable, just like the ones directly
created in the current blend-file.

### Options

Section anchor. ^rst-fdd57d8fd3fa1ce9

The operation available from the Outliner's context menu has no options
and only affects the selected data-blocks.

The operation available from the 3D Viewport only affects the selected objects,
but it can also make local the objects' dependencies:

**Type**
Whether to localize only the objects themselves, or also their data and materials.

## Known Limitations

Section anchor. ^rst-aceffafdc9b47994

For the most part, linking data will work as expected.
However, there are some limitations to be aware of.

### Circular Dependencies

Section anchor. ^rst-28693b21176a3b17

In general, dependencies should not go in both directions.
Attempting to link or append data which links back to the current file will likely result in missing links.

### Scene-Level Settings

Section anchor. ^rst-717c5ac5838d5fbf

Scene-level settings such as the [Rigid Body World](../../physics/rigid_body/world.md) will not
be copied when linking objects. As an alternative, you can link the
entire scene and use it as a [bpy.types.Scene.background_set](../../scene_layout/scene/properties.md#^rst-7673f2f7d079f28a).

Reference anchor: `files-linked_libraries-known_limitations-compression`. ^rst-a1ceb46facd47c61

### Compression & Memory Use

Section anchor. ^rst-7254831392b7f5fe

Referencing [compressed](../blend/open_save.md#^rst-7d54ac101142ed65) blend-files may need a lot of
memory because they have to be loaded in their entirety, even if you only link/append
a small part of them. Once the data-blocks are loaded, however, memory usage is the same.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/linked_libraries/link_append.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/linked_libraries/link_append.html)
