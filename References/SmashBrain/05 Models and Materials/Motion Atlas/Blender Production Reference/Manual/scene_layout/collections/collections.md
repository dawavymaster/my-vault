---
title: "Collections"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/collections/collections.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/collections/collections.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/collections/collections.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.Collection`. ^rst-115c8a03561f2e24

Reference anchor: `bpy.ops.collection`. ^rst-032fb227fa983e80

# Collections

Section anchor. ^rst-b11dd8d7b87b9550

There can be many objects in a scene: A typical stage scene consists of furniture, props,
lights, and backdrops.
Blender helps you keep everything organized by allowing you to group like objects together.
Objects can be grouped together without any kind of transformation relationship (unlike parenting).
Collections are used to just logically organize your scene,
or to facilitate one-step appending or linking between files or across scenes.

Reference anchor: `scene-layout_collections_collections_tab`. ^rst-1be02fbac90ce686

## Collections Tab

Section anchor. ^rst-ea2a657ad3781a16

**UI reference**
:Menu:      **Properties → Collection Properties**
Collection properties tab allows convenient access to properties for the active collection.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_collections_property_panel.png).
Collection properties.

### Visibility

Section anchor. ^rst-08887c4af5332cb5

Reference anchor: `bpy.types.Collection.hide_select`. ^rst-f0853123a61b109d

**Selectable**
Toggles the ability to select the objects of this collection in the 3D Viewport.

This is useful for if you have placed something in the scene and
do not want to accidentally select it when working on something else for example references images.

Reference anchor: `bpy.types.Collection.hide_render`. ^rst-9c20cb1a424d6066

**Show In -- Renders**
Enables/disables visibility of the collection in renders.

Reference anchor: `bpy.types.LayerCollection`. ^rst-fa5e93f5fa3c4cfa

#### View Layer

Section anchor. ^rst-69796b4e611ec535

Each collection in a scene can be configured per [View Layer](../../render/layers/index.md)
to control how its contents appear in the render.
These settings allow for flexible render setups by including or excluding specific collections,
masking objects, or limiting their contribution to indirect effects.

Reference anchor: `bpy.types.LayerCollection.exclude`. ^rst-24c55ae4b97a9135

**Include**
Includes this collection in the active View Layer.
When disabled, all objects in the collection will be excluded from the render, the 3D Viewport, and the Outliner
for the current view layer.

This is useful for rendering alternate versions of a scene or isolating elements for compositing.

Reference anchor: `bpy.types.LayerCollection.holdout`. ^rst-382257632eb6006f

**Holdout**
Marks all objects in this collection as holdouts in the active view layer.

Holdouts render as transparent regions in the final image, effectively masking out anything behind them. This is
typically used in compositing workflows to create cutouts or to separate foreground and background elements.

**See also**
[Holdout Shader Node](../../render/shader_nodes/shader/holdout.md)
Reference anchor: `bpy.types.LayerCollection.indirect_only`. ^rst-231bcd74dc97f98a

**Indirect Only **Cycles Only****
Objects in this collection will not appear directly in the rendered image,
but they will still contribute indirectly through lighting, shadows, and reflections.

This is useful for rendering clean product shots while preserving realistic environmental lighting or reflections.

### Instancing

Section anchor. ^rst-59c951b487a779b0

Reference anchor: `bpy.types.Collection.instance_offset`. ^rst-629262177a48ebde

**Instance Offset X, Y Z**
Applies a spatial offset of the instanced collections from the original object's origin.

Reference anchor: `collections-exporters`. ^rst-2a395accbb6b7403

### Exporters

Section anchor. ^rst-4eb434af4fb29833

Each collection can be exported to a number of various file formats.
These exporters are available globally, see [Importing & Exporting Files](../../files/import_export/index.md),
however, this panel streamlines the process of re-exporting the same asset(s) repeatedly.
For example when creating glTF assets for a game and iterating on the look,
or when using Blender in a studio pipeline to create USD assets.

The following file formats are supported, see each for the documentation of export parameters:

- [Alembic](../../files/import_export/alembic.md)
- [Universal Scene Description](../../files/import_export/usd.md)
- [Wavefront OBJ](../../files/import_export/obj.md)
- [Stanford PLY](../../files/import_export/ply.md)
- [FBX (Legacy)](../../files/import_export/fbx_legacy.md)
- [glTF 2.0](../../addons/scene_gltf2.md)

Reference anchor: `bpy.types.Collection.active_exporter_index`. ^rst-64da68f936e7b223

**Exporter List**
A [list view](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) of all the enabled exporters for the active collection.
The selecting an exporter from the list will show it's options in a sub panel below.

Reference anchor: `bpy.ops.collection.exporter_add`. ^rst-a674906c6cdf9121

**[icon omitted: add] (Add Exporter)**
Opens a menu to choose an exporter to add.

Reference anchor: `bpy.ops.collection.exporter_remove`. ^rst-05145f0113f89852

**[icon omitted: remove] (Remove Exporter)**
Removes the selected exporter.

Reference anchor: `bpy.ops.collection.export_all`. ^rst-b232c5442e319ead

**Export All**
Exports all exports for the active collection.

**Tip**
Use **File → Export All Collections** to export all exporters for all collections.

Reference anchor: `scene_layout-collections-line-art`. ^rst-ba2c0882bb8690e0

### Line Art

Section anchor. ^rst-5adeb2a4c688b3c2

Reference anchor: `bpy.types.Collection.lineart_usage`. ^rst-ea68bbb8233805cf

**Usage**
How the collection is loaded into Line Art.
Child objects of the collection can override this setting
if they wish in [Object Properties](../object/properties/line_art.md#^rst-257180f32ea5f49a).

- :Include: Generate feature lines for this collection.
**:Occlusion Only:**
Objects in the collection will only cause occlusion to existing feature lines
and their geometry stay invisible.
**:Exclude:**
Objects in this collection will not be loaded into Line Art at all.
**:Intersection Only:**
Objects in the collection will only produce intersection lines in
the scene and their own geometry stay invisible.
- :No Intersection: Include this collection but do not generate intersection lines.
- :Force Intersection: Generate intersection lines even with objects that disabled intersection.

Reference anchor: `bpy.types.Collection.lineart_use_intersection_mask`. ^rst-9a45384de6bc78c4

**Collection Mask**
Use custom intersection mask for faces in this collection.
Intersection masks can be used by the Line Art modifier to filter lines.
See [Collection Masks](../../grease_pencil/modifiers/generate/line_art.md#^rst-e119c222812ade13) for more information.

Reference anchor: `bpy.types.Collection.lineart_intersection_mask`. ^rst-8a0e5983efbd51a5

**Mask**
Intersections generated by this collection will have this mask value.

Reference anchor: `bpy.types.Collection.use_lineart_intersection_priority`. ^rst-1ffd339bc50917a6

Reference anchor: `bpy.types.Collection.lineart_intersection_priority`. ^rst-f9b0e35a42106d18

**Intersection Priority**
Assigns an intersection priority value for this collection.
The intersection line will be included into the object with the higher intersection priority value.

### Custom Properties

Section anchor. ^rst-a827389d7a9245b8

Create and manage your own properties to store data in the collection's data block.
See the [Custom Properties](../../files/custom_properties.md#^rst-180c031bb6ccd1fb) page for more information.

## Collections Menu

Section anchor. ^rst-bfdc58f1ef08e494

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Collection**
The *Collections* menu provides tools for organizing and managing objects within collections.
Collections are used to group objects for easier scene organization,
visibility control, and rendering management.
Objects can belong to one or multiple collections, allowing flexible structuring of complex scenes.

Reference anchor: `bpy.ops.object.move_to_collection`. ^rst-6391716af2ba6a04

**Move to Collection **M****
Moves the selected objects to a different collection.
The menu allows choosing an existing collection, creating a new one,
or moving the objects to the *Scene Collection* (the root level of the scene).
Once moved, the objects are removed from their previous collection unless they are also linked elsewhere.

Reference anchor: `bpy.ops.object.link_to_collection`. ^rst-a1e4133d20340783

**Link to Collection **Shift-M****
Links the selected objects to an additional collection without removing them from their existing collections.
This allows the same object to appear in multiple collections simultaneously,
useful for managing shared elements across different scene layers or views.
A new collection can also be created from the menu.
**Create New Collection **Ctrl-G****
Creates a new collection and adds the selected object(s) to it.
The name of the new collection can be specified in
the *Create New Collection* [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.
This collection is not linked to the active scene.
**Remove from Collection **Ctrl-Alt-G****
Remove the selected objects from a collection. If the object belongs to more than one collection,
a pop-up lets you select the collection and an option to remove it from all collections.
**Remove from All Collections **Shift-Ctrl-Alt-G****
Remove the selected objects from all collections.
**Add Selected to Active Objects Collection **Shift-Ctrl-G****
Adds the selected objects to one of the collections active object belongs to.
Optionally add to \"All Collections\"
to ensure selected objects are included in the same collections as the active object.
**Remove Selected from Active Collection **Shift-Alt-G****
Causes the selected objects to be removed from the collections to which the active object belongs.
**Hide Other Collections **Ctrl-H****
Hides collections which were not selected.

Reference anchor: `scene-layout_collections_collections_panel`. ^rst-1b64777127764820

## Collections Panel

Section anchor. ^rst-f946c5ad2e880eb1

**UI reference**
:Mode:      Object Mode
:Panel:     **Object tab → Collections**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_collections_collections_panel.png).
Collections panel.

All collections that an object has been assigned to are listed in the Properties
**Object tab → Collections panel**.

**Add to Collection**
Adds the selected object to a collection.
A pop-up lets you specify the collection to add to.
**[icon omitted: add] (Add to Collection)**
Creates a new collection and adds the selected object to it.

**Name**
To rename a collection, simply click in the collections name field.
**[icon omitted: x] (Remove Collection)**
Removes the object from the specified collection.
**[icon omitted: downarrow_hlt] (Collection Specials)**
Unlink Collection, Select Objects in Collection, Set Offset from Cursor
**X, Y, Z**
Applies a spatial offset of the instanced collections from the original object's origin.

**See also: Appending or Linking Collections**
To append a collection from another blend-file,
consult [this page](../../files/linked_libraries/index.md).
In summary, **File → Link/Append Link**, Select a blend-file, and then the collection.

**Tip: Selecting Collections**
Collections can be selected, see [Select Grouped](../object/selecting.md#^rst-112c35d17b858989) for more information.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/collections/collections.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/collections/collections.html)
