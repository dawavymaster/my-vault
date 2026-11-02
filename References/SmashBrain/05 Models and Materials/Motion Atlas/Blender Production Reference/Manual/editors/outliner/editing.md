---
title: "Editing Outliner Data"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/outliner/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Editing Outliner Data

Section anchor. ^rst-207b19c4de2d2bee

Reference anchor: `editors-outliner-editing-context_menu`. ^rst-b42fb71bc6e6bc23

## Context Menu

Section anchor. ^rst-e1920fc56e5f8553

Show the context menu for a data-block with **RMB** on the icon or name.
Depending on the type of the selected data-block(s), you will have all or part of the following options:

**Copy/Paste**
Copies/pastes the selected data-blocks.

Reference anchor: `bpy.ops.outliner.delete`. ^rst-067c392da6a33980

**Delete **X**, **Delete****
Removes all usages of the selected data-blocks. Objects are removed from all scenes,
materials are removed from all meshes, and so on.

**Note**
Pressing these shortcuts while hovering over the 3D Viewport will instead *Unlink* the selected objects,
removing them only from the current scene.

**Delete Hierarchy**
As above, but also affects child collections/objects. Note that if you run this on a collection,
child objects that (also) belong to another collection will not be deleted.

**Select**
Adds the items that are selected in the Outliner to the selection in the 3D Viewport. This is only
useful when [Sync Selection](interface.md#^rst-c04ee61dc0c71479) is disabled,
as when it's enabled (which is the default), the Outliner selection is synchronized to the
3D Viewport automatically.

**Select Hierarchy**
Adds the children of the selected items to the selection in the Outliner. If *Sync Selection* is enabled,
this also adds them to the selection in the 3D Viewport.

**Deselect**
Removes the items that are selected in the Outliner from the selection in the 3D Viewport.

**Unlink**
Removes the current usage of the data-block while keeping any others. Objects are only removed
from the current scene, materials are only removed from the current mesh, and so on.

Reference anchor: `editors-outliner-editing-collections`. ^rst-0523528e205e539b

### Collections

Section anchor. ^rst-3a01e4ad2a6c0603

[Collections](../../scene_layout/collections/index.md) let you organize the content of a scene.
They can contain objects as well as other collections.

Reference anchor: `bpy.ops.outliner.collection_new`. ^rst-7c753eca31da2b96

**New**
Creates a new collection.

Reference anchor: `bpy.ops.outliner.collection_duplicate`. ^rst-1b2bfc8be9bf2c90

**Duplicate Collections**
Recursively duplicates the collection including all child collections, objects, and object data.

Reference anchor: `bpy.ops.outliner.collection_duplicate_linked`. ^rst-04d2b85dd057ef88

**Duplicate Linked**
Recursively duplicates the collection including child collections and objects,
but reuses object data.

Reference anchor: `bpy.ops.outliner.collection_instance`. ^rst-ec7f4f24901d5c6f

**Instance to Scene**
Creates a new [collection instance](../../scene_layout/object/properties/instancing/collection.md).

#### Visibility

Section anchor. ^rst-fe508996b2d1af45

Controls the collection's visibility in the 3D Viewport and the final render.

Reference anchor: `bpy.ops.outliner.collection_isolate`. ^rst-eb85b55461c21809

**Isolate**
Shows the selected collection (as well as its child and parent collections)
and hides all the others.

Reference anchor: `bpy.ops.outliner.collection_show`. ^rst-d63ed5f15029e056

Reference anchor: `bpy.ops.outliner.collection_hide`. ^rst-156b8b015753ff85

**Show/Hide**
Changes the [Hide in Viewports](interface.md#^rst-f87dd624ecbdecb2) setting
for the selected collections.

Reference anchor: `bpy.ops.outliner.collection_show_inside`. ^rst-589e382560d59fce

Reference anchor: `bpy.ops.outliner.collection_hide_inside`. ^rst-9a5351e0879c6789

**Show/Hide Inside**
Changes the [Hide in Viewports](interface.md#^rst-f87dd624ecbdecb2) setting
for the selected collections and all their children.

Reference anchor: `bpy.ops.outliner.collection_enable`. ^rst-60a57176776e2c01

Reference anchor: `bpy.ops.outliner.collection_disable`. ^rst-bd8081b0965f8c17

**Enable/Disable in Viewports**
Changes the [Disable in Viewports](interface.md#^rst-f2bdecf92f4a867c) setting
for the selected collections.

Reference anchor: `bpy.ops.outliner.collection_enable_render`. ^rst-ff73db8a4b334201

Reference anchor: `bpy.ops.outliner.collection_disable_render`. ^rst-011a8474334d19b9

**Enable/Disable in Renders**
Changes the [Disable in Renders](../../scene_layout/collections/collections.md#^rst-9c20cb1a424d6066) setting
for the selected collections.

#### View Layer

Section anchor. ^rst-64dcbe740ba4499a

Controls the collection's interactions with the [View Layer](../../render/layers/introduction.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_layers_introduction_viewlayer-collection.png).
Collection/View layer settings.

Reference anchor: `bpy.ops.outliner.collection_exclude_clear`. ^rst-8ed1a966ceac1df1

**Disable from View Layer**
Remove this collection from the active view layer.
Objects that are only in this collection will not be rendered for the active view layer.
This is useful to sometimes leave out some object influence for a particular view layer.

Reference anchor: `bpy.ops.outliner.collection_exclude_set`. ^rst-e0f4261a6d53e7ab

**Enable in View Layer**
Add this collection to the active view layer.
Objects inside the collection will be rendered with the active view layer.

Reference anchor: `bpy.ops.outliner.collection_holdout_set`. ^rst-6d5f23b57b3f7a2f

**Set Holdout**
Enables the [Holdout](../../scene_layout/collections/collections.md#^rst-382257632eb6006f) property for the selected collections.
Objects inside this collection will generate a holdout/mask in the active view layer.

Reference anchor: `bpy.ops.outliner.collection_holdout_clear`. ^rst-3f733663b7c2bcee

**Clear Holdout**
Disables the *Holdout* property for the selected collections.

Reference anchor: `bpy.ops.outliner.collection_indirect_only_set`. ^rst-6b679894908dc3e4

**Set Indirect Only **Cycles Only****
Enables the [Indirect Only](../../scene_layout/collections/collections.md#^rst-231bcd74dc97f98a) property for the selected collections.
Objects inside this collection will only contribute to the final image indirectly through shadows and reflections.

Reference anchor: `bpy.ops.outliner.collection_indirect_only_clear`. ^rst-96fea8aa63d78938

**Clear Indirect Only **Cycles Only****
Disables the *Indirect Only* property for the selected collections.

-----

Reference anchor: `bpy.ops.outliner.collection_color_tag_set`. ^rst-552dfcb02437adc3

**Set Color Tag**
Assigns or clears a collection's [color tag](../../scene_layout/collections/introduction.md#^rst-7b4d46a3e6cb05bf)
for the selected collection.

Reference anchor: `bpy.ops.outliner.id_operation`. ^rst-a253af9d4dd0cb6d

### ID Data

Section anchor. ^rst-4581adbe30a25a80

**Unlink**
Removes the current usage of the data-block while keeping any others
(e.g. removing a material from only the current mesh).
**Make Local**
Turns an [externally linked](../../files/linked_libraries/link_append.md) data-block into a local one.
**Make Single User**
This menu item is not currently functional. You can use the *User Count* button in the
[Data-Block Menu](../../interface/controls/templates/data_block.md) instead.
**Delete**
Deletes the selected data-block.
**Remap Users**
Replaces all usages of the selected data-block by a different one. For example,
you could use this to globally replace a material by another.
**Copy/Paste**
Copies/pastes selected data-blocks.
**Add/Clear Fake User**
Adds/removes a [fake user](../../files/data_blocks.md#^rst-352fc6324e1ad566), which prevents unused data-blocks
from getting automatically deleted when saving and reloading the blend-file.
**Rename **F2****
Renames the selected data-block.
**Select Linked**
Selects the data-blocks that use the currently selected one (e.g. selecting all the objects that use the
selected material). See [bpy.ops.object.select_linked](../../scene_layout/object/selecting.md#^rst-77804b7d2832b91a).
**Pack**
Packs the external file associated with the selected data-block into
the blend-file, making it available without the original external file.

This is supported by data-block types that reference external files,
such as images and sounds.

See [Packing Resources](../../files/blend/packed_data.md#^rst-7273a3e12e2cff40) for more information.

### Mark as Asset

Section anchor. ^rst-6611c3f40f461c47

See [bpy.ops.asset.mark](../../files/asset_libraries/introduction.md#^rst-5b57c2a153c23372).

### Clear Asset

Section anchor. ^rst-a1d8132f2096d660

See [bpy.ops.asset.clear](../../files/asset_libraries/introduction.md#^rst-038c5b30d765006a).

### Clear Asset (Set Fake User)

Section anchor. ^rst-ddd63fa1e1d9b327

See [assets-clear-set-fake-user](../../files/asset_libraries/introduction.md#^rst-0bd9e1ada3e52cb9).

### Library Override

Section anchor. ^rst-4975068481436b70

See [Library Overrides](../../files/linked_libraries/library_overrides.md).

### View

Section anchor. ^rst-3a9b13a8b60f4476

Reference anchor: `bpy.ops.outliner.show_active`. ^rst-c49c39e65fd097b8

**Show Active **Period****
Centers the tree to the active item.

Reference anchor: `bpy.ops.outliner.expanded_toggle`. ^rst-c6d8ee5273da58d3

**Expand/Collapse All **Shift-A****
Expands/collapses every single item in the tree.

Reference anchor: `bpy.ops.outliner.show_hierarchy`. ^rst-32942ac9683318e4

**Show Object Hierarchy **Home****
Expands all objects that have child objects, and collapses all objects that don't.

Reference anchor: `bpy.ops.outliner.show_one_level`. ^rst-95e8d90d4bcaf251

**Show/Hide One Level **NumpadPlus**/ **NumpadMinus****
Expands/collapses a level down/up the tree across all items.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/outliner/editing.html)
