---
title: "Interface"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/outliner/interface.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/interface.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/interface.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Interface

Section anchor. ^rst-5e83494326ebb103

## Header

Section anchor. ^rst-0a9b995b4d5ace45

Reference anchor: `bpy.types.SpaceOutliner.display_mode`. ^rst-8a5a5901ee0111d4

### Display Mode

Section anchor. ^rst-25a3f8965fd117aa

This header dropdown lets you choose what the Outliner should show.

**:Scenes:**
Shows the [view layers](../../render/layers/introduction.md),
[collections](../../scene_layout/collections/introduction.md),
and objects across all scenes.
**:View Layer:**
Shows the collections and objects in the current view layer of the current scene.
**:Video Sequencer:**
Shows the images and videos that are used in the [Video Sequencer](../../video_editing/index.md).

Reference anchor: `outliner-blender-file-mode`. ^rst-8ef37241463bbe89

**:Blender File:**
Lists all data in the current blend-file. On the right side of the list, a shield icon shows the number
of users -- clicking it adds or removes a [fake user](../../files/data_blocks.md#^rst-352fc6324e1ad566).
**:Data API:**
Lists every [data-block](../../files/data_blocks.md) in the file along with any properties that it might have.
**:Library Overrides:**
Shows the [library overrides](../../files/linked_libraries/library_overrides.md).
Separated further into two view modes:

Reference anchor: `bpy.types.SpaceOutliner.lib_override_view_mode`. ^rst-a2e6692ea830b95b

**:Properties:**
Shows the data-blocks that have overridden properties in a list grouped by type.
You can expand each data-block to see and change these properties.
**:Hierarchies:**
Shows the overridden data-blocks in a tree that visualizes their hierarchy.
This includes parent data-blocks that were overridden implicitly.
For example, if you created an override for a material,
this tree would show the hierarchy object > mesh > material.

Reference anchor: `bpy.ops.ed.lib_id_override_editable_toggle`. ^rst-afe598a3c5c7c39e

This view also shows a column of icons on the right that let you toggle whether
each override is editable.
**:Unused Data:**
Lists the data-blocks that are unused or only have a [fake user](../../files/data_blocks.md#^rst-352fc6324e1ad566).
You can add/remove a fake user by clicking the shield icon on the right.

Unused data-blocks are automatically deleted when saving and reloading the file.
You can also delete them manually by clicking *Purge* in the header.

Reference anchor: `bpy.types.SpaceOutliner.filter_text`. ^rst-210e521e096fa0b7

### Search

Section anchor. ^rst-b72ec0ccb272e86f

The textbox lets you filter the tree by typing a substring. You can focus it using **Ctrl-F**
or clear it using **Alt-F**.

Reference anchor: `editors-outliner-interface-filter`. ^rst-49a8e63b1825b5f9

### Options

Section anchor. ^rst-a5500ad0ae12ae80

The funnel icon in the header offers further control over what is displayed in the editor.
Depending on the *Display Mode*, some options are not available.

Reference anchor: `bpy.types.SpaceOutliner.show_restrict_column`. ^rst-9b7dd1140f04db20

**Restriction Toggles**
Set which [Restriction Toggles](interface.md#^rst-f3aceaecad1e37d4) should be visible.

Reference anchor: `bpy.types.SpaceOutliner.use_sort_alpha`. ^rst-098939482287e39e

**Sort Alphabetically**
Sort the entries alphabetically.

Reference anchor: `bpy.types.SpaceOutliner.use_sync_select`. ^rst-c04ee61dc0c71479

**Sync Selection**
Whether to synchronize the Outliner selection to and from the
[3D Viewport](../3dview/index.md) and
[Video Sequencer](../../video_editing/index.md) editors.

Reference anchor: `bpy.types.SpaceOutliner.scroll_to_active`. ^rst-7d19bf6093da8669

**Scroll to Active**
Scroll the active item into view when it changes outside of the outliner.

Reference anchor: `bpy.types.SpaceOutliner.expand_on_focus`. ^rst-1854bf6adf0c32ae

**Expand on Focus**
Uncollapse the active item when scrolling it into view.

Reference anchor: `bpy.types.SpaceOutliner.show_mode_column`. ^rst-f823145a5e9f5f67

**Show Mode Column**
Show the column for toggling the [object interaction mode](../3dview/modes.md).

#### Search

Section anchor. ^rst-0cc5d0a84ed80b4d

Reference anchor: `bpy.types.SpaceOutliner.use_filter_complete`. ^rst-78f537042ba5cebc

**Exact Match**
Only show the items whose name fully matches the [search text](interface.md#^rst-210e521e096fa0b7)
rather than only containing it as a substring.

Reference anchor: `bpy.types.SpaceOutliner.use_filter_case_sensitive`. ^rst-95dd293aeddda63b

**Case Sensitive**
Take lower/upper case into account when comparing the search text to the item names.

#### Filter

Section anchor. ^rst-af04b61994e92f28

Reference anchor: `bpy.types.SpaceOutliner.use_filter_view_layers`. ^rst-0e7babf589c3dd20

**All View Layers**
Show all the [view layers](../../render/layers/index.md) in the scene instead of only the active one.
Combined with disabling the *Objects* filter, this gives a compact overview of all the collections in relation
to the view layers.

Reference anchor: `bpy.types.SpaceOutliner.use_filter_collection`. ^rst-cc53c7358a600a33

**Collections**
Show the collections in the scene hierarchy. Only the collections themselves are hidden when this option
is disabled; the objects within them remain visible.

Reference anchor: `bpy.types.SpaceOutliner.use_filter_object`. ^rst-ab388dfda5b4f7f8

**Objects**
Show the objects in the scene hierarchy. Disabling this gives you an overview of just the collections.

Reference anchor: `bpy.types.SpaceOutliner.filter_invert`. ^rst-44a94afa2e930283

Reference anchor: `bpy.types.SpaceOutliner.filter_state`. ^rst-1d4f1ab0d3a45919

**Object State**
List the objects based on their state or restrictions.
The results can be inverted using the *Invert* toggle button.

**:All:**
Show all objects.
**:Visible:**
Only show the objects that are visible in the 3D Viewport.
This takes both the *Hide in Viewports* and *Disable in Viewports* settings into account;
see [editors-outliner-interface-restriction_columns](interface.md#^rst-3808f514fa55eea1).
**:Selected:**
Only show the object(s) that are currently [selected](../../scene_layout/object/selecting.md)
in the 3D Viewport.
**:Active:**
Only show the active object (typically the one that was selected last).
**:Selectable:**
Only show the objects that can be selected in the 3D Viewport;
see [editors-outliner-interface-restriction_columns](interface.md#^rst-3808f514fa55eea1).

Reference anchor: `bpy.types.SpaceOutliner.use_filter_object_content`. ^rst-d9e24187007c4f5f

**Object Contents**
List relevant materials, modifiers, mesh data and so on as children of each object.

Reference anchor: `bpy.types.SpaceOutliner.use_filter_children`. ^rst-1935e919ff2dfe08

**Object Children**
Show [child objects](../../scene_layout/object/editing/parent.md) as child nodes in the Outliner tree.
When disabled, child objects are shown as sibling nodes instead (unless they're in a different collection
than their parent, in which case they're not shown in the parent's collection at all).

Reference anchor: `bpy.types.SpaceOutliner.use_filter_object_mesh`. ^rst-7f42a07b4217dd5c

Reference anchor: `bpy.types.SpaceOutliner.use_filter_object_light`. ^rst-4f6b5bb67b08695b

Reference anchor: `bpy.types.SpaceOutliner.use_filter_object_camera`. ^rst-6ebe4035aee5605e

Reference anchor: `bpy.types.SpaceOutliner.use_filter_object_grease_pencil`. ^rst-ad02937fdc580601

Reference anchor: `bpy.types.SpaceOutliner.use_filter_object_empty`. ^rst-7daa209fbb78ede7

Reference anchor: `bpy.types.SpaceOutliner.use_filter_object_others`. ^rst-4cfe2d565ff6e7f5

**Meshes/Lights/...**
Lets you filter out objects by type.

Reference anchor: `bpy.types.SpaceOutliner.use_filter_lib_override_system`. ^rst-2c76b7fae8e60679

**System Overrides**
Shows the data-block properties that are defined/controlled automatically (e.g. to make data-blocks
point to overridden data instead of the original). Only available in the *Library Overrides*
[Display Mode](interface.md#^rst-25a3f8965fd117aa).

### Miscellaneous

Section anchor. ^rst-0e2f735ae04ca823

Some options in the header will only show if compatible with the active [Display Mode](interface.md#^rst-25a3f8965fd117aa).

**New Collection **View Layer****
Add a new collection inside the selected one.
**Filter by Type **Blender File** **Unused Data****
Restrict the type of the data-blocks shown in the Outliner.
**Keying Sets (Data API) **Data API****
Add/Remove the selected property to/from the active [Keying Set](../../animation/keyframes/keying_sets.md).
**Drivers**
Add/Remove [Drivers](../../animation/drivers/index.md) to the selected item.

Reference anchor: `bpy.ops.outliner.orphans_purge`. ^rst-7101a5a2b1609713

**Purge (Orphan Data) **Unused Data****
Opens a dialog to remove unused data-blocks from both the current blend-file or any
[Linked Data](../../files/linked_libraries/link_append.md) (cannot be undone).

**Local Data-Blocks**
Removes unused data-blocks from the current blend-file.
**Linked Data-Blocks**
Removes unused data-blocks from [Linked Data](../../files/linked_libraries/link_append.md).
**Recursive Delete**
Removes data-blocks only used by unused data-blocks,
ensuring that no orphaned data-blocks remain after execution.

## Main Region

Section anchor. ^rst-90eb95a8690b4c85

### Object Interaction Mode

Section anchor. ^rst-e3a5c4ad799f612f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_outliner_interface_mode-icons.png).
Mode icons. Two objects are currently in Edit Mode; a third could be added.

If a selected object is in an [interaction mode](../3dview/modes.md)
other than the default Object Mode, the Outliner shows an icon representing
this mode on the left.

If the active object has such an icon, the Outliner also shows a dot next to
objects of the same type. You can click such a dot to switch over to a different
object while staying in the same mode.

If the mode supports [3dview-multi-object-mode](../3dview/modes.md#^rst-0ddcfe7539cf1302), you can also click a
dot with **Ctrl-LMB** to *add* an object to the mode.

You can click the mode icon of the active object to switch it (and any other objects
in case of Multi-Object Editing) back to Object Mode. You can also **Ctrl-LMB**
the mode icon of a selected -- but not active -- object to switch only that object
back to Object Mode.

Reference anchor: `editors-outliner-interface-restriction_columns`. ^rst-3808f514fa55eea1

### Restriction Toggles

Section anchor. ^rst-f3aceaecad1e37d4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_outliner_interface_restriction-toggles.png).
> Figure option: :align: right
Restriction toggles.

The right side of the Outliner shows a series of toggle icons for every collection,
object, bone, modifier, and constraint. These can be used to make the item invisible,
unselectable, and so on.

**Note**
Only a few icons are shown by default. You can use the [Filter](interface.md#^rst-af04b61994e92f28) pop-over to
show additional ones.

Clicking an icon with **Shift-LMB** toggles it for the item and all its children.

Clicking a collection's icon with **Ctrl-LMB** enables it for the collection (and its
parent/child collections) and disables it for all others. Clicking again enables it for the others again.

**[icon omitted: checkbox_hlt] Exclude from View Layer **Collections****
Toggles the collection's inclusion in the current [View Layer](../../render/layers/index.md).
When excluded, contents will be hidden in the 3D Viewport, the render, and the Outliner.
See [bpy.types.LayerCollection.exclude](../../scene_layout/collections/collections.md#^rst-24c55ae4b97a9135) for more information.

Reference anchor: `bpy.types.ObjectBase.select`. ^rst-771404c79775151b

**[icon omitted: restrict_select_off] Disable Selection**
Toggles whether the object or collection can be selected in the 3D Viewport.
This can be useful for, say, reference images that you only want to display and never select/move.

See more information for:

  - [Collections](../../scene_layout/collections/collections.md#^rst-f0853123a61b109d)
  - [Objects](../../scene_layout/object/properties/visibility.md#^rst-6e8068dd1f01b60d)

Reference anchor: `bpy.ops.outliner.hide`. ^rst-f3376b2f9337d87a

Reference anchor: `bpy.types.ObjectBase.hide_viewport`. ^rst-89175347162b5786

Reference anchor: `bpy.types.LayerCollection.hide_viewport`. ^rst-f87dd624ecbdecb2

**[icon omitted: hide_off] Hide in Viewports**
Toggles the visibility of the object or collection in (only) the 3D Viewport, for the current view layer.
The render is not affected.

As an alternative to clicking this icon, you can press **H** while hovering over the
3D Viewport to hide the selected objects or **Shift-H** to hide all unselected objects;
use **Alt-H** to unhide all objects.

This setting only applies within the current blend-file: when you
[Link or Append](../../files/linked_libraries/link_append.md) it to another
blend-file, all collections and objects will be visible there.

Objects hidden this way are still part of the view layer,
so they still get evaluated and affect playback performance.

**See also**
Collections can be hidden for individual 3D Viewports;
see [Local Collections](../3dview/sidebar.md#^rst-a0c8d234c2a20f32) in the Sidebar.

Reference anchor: `bpy.types.Collection.hide_viewport`. ^rst-f2bdecf92f4a867c

**[icon omitted: restrict_view_off] Disable in Viewports**
Toggles the visibility of the object or collection in (only) the 3D Viewport, for all view layers.
The render is not affected.

This setting is separate from *Hide in Viewports*. An object needs to have both settings
enabled to be visible. You can use this one for "long-term invisibility,"
keeping an object invisible even after pressing **Alt-H**.

This setting carries over to other blend-files when linking or appending.

Objects hidden this way are no longer part of the view layer,
so they no longer get evaluated and don't affect playback performance.

**[icon omitted: restrict_render_off] Disable in Renders**
Toggles the visibility of the object or collection in (only) the render,
for all view layers. The 3D Viewport is not affected.

This is typically used for supporting objects that help modeling and animation
yet don't belong in the final image.

**[icon omitted: holdout_off] Holdout **Collections****
Toggles the collection's [Holdout](../../scene_layout/collections/collections.md#^rst-382257632eb6006f) property,
which makes the objects in the collection cut a fully transparent hole into the render output of the view layer.

**[icon omitted: indirect_only_off] Indirect Only **Collections** **Cycles****
Toggles the collection's [Indirect Only](../../scene_layout/collections/collections.md#^rst-231bcd74dc97f98a) property.
Objects inside this collection will only contribute to the final image indirectly through shadows and reflections.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/outliner/interface.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/outliner/interface.html)
