---
title: "Editing"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.PreferencesEdit`. ^rst-fc7197e2bc3f8bc0

# Editing

Section anchor. ^rst-944313bbe3808e11

These preferences control how several tools will interact with your input.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_editing.webp).
## Objects

Section anchor. ^rst-038135f540e60a5f

### New Objects

Section anchor. ^rst-4074a5f6b6cfd061

Reference anchor: `bpy.types.PreferencesEdit.material_link`. ^rst-f57b7ee37912ab53

**Link Materials To**
To understand this option properly, you need to understand how Blender works with Objects.
Almost everything in Blender is organized in a hierarchy of data-blocks.
A data-block can be thought of as containers for certain pieces of information. For example,
the Object data-block contains information about the Object's location, rotation, and scale
while the associated linked Object Data's data-block contains information about the mesh.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_editing_data-blocks-hierarchy.png).
Example for a mesh.

A material may be linked in two different ways:

**:Object Data:**
Any created material will be created as part of the Object Data's data-block.
**:Object:**
Any created material will be created as part of the Object's data-block.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_editing_data-blocks-link.png).
A material linked to Object Data (left) and Object (right).

**See also**
[Read more about Blender's Data System](../../files/index.md).
Reference anchor: `bpy.types.PreferencesEdit.object_align`. ^rst-17ddc99f20b3c779

**Align to**
**:World:**
New objects align with world coordinates.
**:View:**
New object align with view coordinates.
**:3D Cursor:**
New objects align to the 3D cursor's orientation.

Reference anchor: `bpy.types.PreferencesEdit.use_enter_edit_mode`. ^rst-c83850d2ca14b3c9

**Enter Edit Mode**
If selected, Edit Mode is automatically activated when you create a new object.

Reference anchor: `bpy.types.PreferencesEdit.collection_instance_empty_size`. ^rst-8f997bb07ae204ab

**Instance Empty Size**
The display size for empties when
a new [collection instance](../../scene_layout/object/properties/instancing/collection.md) is created.

Reference anchor: `bpy.types.PreferencesEdit.use_duplicate`. ^rst-a250b044e8b9dbd7

### Copy on Duplicate

Section anchor. ^rst-604d23ed8c9decbf

The checkboxes define what data is copied with a duplicated object and
what data remains linked. Any boxes that are checked will have their data copied along with
the duplication of the object. Any boxes that are not checked will instead have their data linked
from the source object that was duplicated.

For example, if you have *Mesh* checked,
then a full copy of the mesh data is created with the new object,
and each mesh will behave independently of the duplicate.
If you leave the mesh box unchecked then when you change the mesh of one object,
the change will be mirrored in the duplicate object.

The same rules apply to each of the checkboxes in the data-block list.

## 3D Cursor

Section anchor. ^rst-8965928e867692df

Reference anchor: `bpy.types.PreferencesEdit.use_mouse_depth_cursor`. ^rst-25aaf8c12d7b4fa5

**Cursor -- Surface Project**
When placing the cursor by clicking,
the cursor is projected onto the surface under the cursor.

Reference anchor: `bpy.types.PreferencesEdit.use_cursor_lock_adjust`. ^rst-87094c84d27adf82

**Cursor -- Lock Adjust**
When the viewport is locked to the cursor,
moving the cursor avoids the view *jumping* based on the new offset.

## Annotations

Section anchor. ^rst-740890105e321a38

Reference anchor: `bpy.types.PreferencesEdit.grease_pencil_default_color`. ^rst-bf3dcc6636101842

**Default Color**
The default color for new Annotate layers.

Reference anchor: `bpy.types.PreferencesEdit.grease_pencil_eraser_radius`. ^rst-0d8f326782607649

**Eraser Radius**
The size of the eraser used with the Annotate Tool.

**See also**
[Read more about Annotations](../../interface/annotate_tool.md).
Reference anchor: `bpy.types.PreferencesView.use_weight_color_range`. ^rst-50a86fa6a7d32a4b

## Weight Paint

Section anchor. ^rst-0814e9c496f1ec8c

*Mesh skin weighting* is used to control how much a bone deforms the mesh of a character.
To visualize and paint these weights, Blender uses a color ramp (from blue to green, and from yellow to red).
Enabling the checkbox will enable an alternate map using a ramp starting with an empty range.
Now you can create your custom map using the common color ramp options.
For detailed information see the [Color ramps](../../interface/controls/templates/color_ramp.md) page.

## Grease Pencil

Section anchor. ^rst-b8e86821350ea49a

Reference anchor: `bpy.types.PreferencesEdit.grease_pencil_manhattan_distance`. ^rst-b19b4a10eb04d05b

**Manhattan**
The minimum number of pixels the mouse should have moved either
horizontally or vertically before the movement is recorded.
Decreasing this should work better for curvy lines.

Reference anchor: `bpy.types.PreferencesEdit.grease_pencil_euclidean_distance`. ^rst-8790a4d6873c340f

**Euclidean**
The minimum distance that mouse has to travel before movement is recorded.

**See also**
[Read more about Grease Pencil](../../grease_pencil/index.md).
## Text Editor

Section anchor. ^rst-5c4c2223a649019d

Reference anchor: `bpy.types.PreferencesEdit.use_text_edit_auto_close`. ^rst-6266f3d13159a393

**Auto Close Character Pairs**
Automatically insert the corresponding character to close an expression
when typing characters such as quotes, brackets, braces, or parentheses.

Reference anchor: `preferences-editing-node-editor`. ^rst-4f8a18665e5b89be

## Node Editor

Section anchor. ^rst-40d520faa17fa1df

Reference anchor: `bpy.types.PreferencesEdit.node_use_insert_offset`. ^rst-ebd9cd6459ab8976

**Auto-Offset**
Automatically offset the following or previous nodes in a chain when inserting a new node.
See [editors-nodes-usage-auto-offset](../../interface/controls/nodes/arranging.md#^rst-b32bce950cf3e310) for more information.

Reference anchor: `bpy.types.PreferencesEdit.node_margin`. ^rst-cde7d70a203f4116

**Auto-offset Margin**
Margin to use for [offsetting nodes](../../interface/controls/nodes/arranging.md#^rst-b32bce950cf3e310).

## Video Sequencer

Section anchor. ^rst-fcf9fa77a0dbe62e

Reference anchor: `bpy.types.PreferencesEdit.clamp_strips_by_default`. ^rst-a74ef5c235144157

**Clamp Strips by Default**
When [slipping or adjusting handles](../../video_editing/edit/montage/editing.md#^rst-2f5f5d7a58be147c),
clamps movement to the underlying content bounds by default to avoid producing extra hold frames or silence.

### New Strips

Section anchor. ^rst-7af43345cef83125

Reference anchor: `bpy.types.PreferencesEdit.default_strip_length`. ^rst-ae0365e03431e65d

**Strip Length**
Default duration, in seconds, of newly added strips that do not have
an inherent duration, such as image or color strips.

Reference anchor: `bpy.types.PreferencesEdit.connect_strips_by_default`. ^rst-6460988d5b7edb6b

**Connect Movie Strips**
Automatically connects the video and audio strips when adding a movie
containing both video and audio, so they can be moved and edited together.

## Miscellaneous

Section anchor. ^rst-0c8741c949eb128e

Reference anchor: `bpy.types.PreferencesEdit.sculpt_paint_overlay_color`. ^rst-8db648a748b3d480

**Sculpt Overlay Color**
Defines a color to be used in the inner part of
the brushes circle when in Sculpt Mode, and it is placed as an overlay to the brush,
representing the focal point of the brush influence.
The overlay color is visible only when the overlay visibility is selected
(clicking at the *eye* to set its visibility), and the transparency of the overlay is
controlled by the alpha slider located at the **Tool tab → Display panel** in the Sidebar.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/editing.html)
