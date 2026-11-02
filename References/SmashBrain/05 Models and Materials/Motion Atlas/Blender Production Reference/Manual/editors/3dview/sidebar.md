---
title: "Sidebar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/sidebar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/sidebar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/sidebar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Sidebar

Section anchor. ^rst-1880f09df49a5375

The *Sidebar* contains context-sensitive panels for viewing and editing
properties related to the 3D Viewport, the current selection, and the active
tool. Press **N** to show or hide the sidebar.

Some tabs are always available, while others are added by Blender features,
add-ons, or the current editor mode.

## Item

Section anchor. ^rst-2802405d79b1e24a

The *Item* tab displays properties of the active selection. The available panels
depend on the selected object type and the current mode.

### Transform

Section anchor. ^rst-fec899fd6e4337b2

Shows the [Transform Properties](../../scene_layout/object/properties/transforms.md)
of the active object or selected element.

Additional panels may be shown depending on the active object type or mode.

## Tool

Section anchor. ^rst-1cc871252508cb2d

The *Tool* tab displays settings for the currently active
[tool](../../interface/tool_system.md), along with any settings defined by the
current workspace.

Unlike the [Adjust Last Operation](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel, which
modifies the most recently executed operation, the settings in this tab control
how the active tool behaves before and during its use.

### Active Tool

Section anchor. ^rst-1a7510833f407449

Shows settings specific to the active tool. The available options depend on the
selected tool and may include properties such as snapping behavior, falloff,
brush settings, selection modes, or other tool-specific options.

These settings remain available while the tool is active and are preserved when
switching between tools or saving the blend-file.

### Workspace

Section anchor. ^rst-b17c00f5645b205e

Shows settings defined by the current [workspace](../../interface/window_system/workspaces.md).

Workspace settings can be used to customize the behavior of tools and editors
for a specific workflow. Since these settings belong to the workspace rather
than the scene or objects, they are shared by all editors within that workspace.

See [workspace-settings](../../interface/window_system/workspaces.md#^rst-059168902f853f1b) for more information.

## View

Section anchor. ^rst-f0518835fac6ea26

The *View* tab contains settings that affect only the current 3D Viewport.
Changes made here do not affect other viewports unless noted otherwise.

### View Panel

Section anchor. ^rst-cc2c971dd265a466

The *View* panel lets you change display and navigation settings for the current 3D Viewport.

Reference anchor: `bpy.types.SpaceView3D.lens`. ^rst-0e43087ad6fd01f2

**Focal Length**
Control the focal length of the 3D Viewport camera.

Reference anchor: `bpy.types.SpaceView3D.clip_start`. ^rst-00c2369efa58345b

Reference anchor: `bpy.types.SpaceView3D.clip_end`. ^rst-5622f50df04f83b9

**Clip Start/End**
Adjust the minimum and maximum distances for geometry to be visible.
Geometry closer than *Start* or further away than *End* will not be shown.

**Note**
In Orthographic view, the viewport uses negative *End* instead of *Start*.

**Warning**
A large clipping range will allow you to see both near and far objects,
but reduces the depth precision resulting in artifacts.

In some cases, a very large range may cause operations that depend on the depth buffer to become unreliable,
although this depends on the graphics card and drivers.

See [Troubleshooting Depth Buffer Glitches](../../troubleshooting/3d_view.md#^rst-45273419e5a3687d) for more information.

Reference anchor: `bpy.types.SpaceView3D.use_local_camera`. ^rst-37f45ebbacd4a8a5

Reference anchor: `bpy.types.SpaceView3D.camera`. ^rst-aeb31ee06a5c2bae

**Local Camera**
Allow this 3D Viewport to have its own [active camera](navigate/camera_view.md),
separate from the global active camera that's defined in the scene.
The selector next to the checkbox lets you choose this camera.

Reference anchor: `bpy.types.View3DOverlay.show_camera_passepartout`. ^rst-ceb1ba9136ba253a

**Passepartout**
Show [camera passepartout](../../render/cameras.md#^rst-ff1ead09549cd576)
when in [camera view](navigate/camera_view.md#^rst-c2b8cfa5cd7f00cc).

Reference anchor: `bpy.types.SpaceView3D.use_render_border`. ^rst-e1bad0fce62570d8

**Render Region**
Use the [Render Region](navigate/regions.md#^rst-a2de2ac5f8bb6b54).
Defining the region with **Ctrl-B** will automatically enable this option.

Note that if you're viewing the scene through the active camera, this option has no effect --
in this case, you instead need to use the checkbox **Output Properties → Format → Render Region**
in the Properties editor. This will affect not just the viewport, but also the final render.

#### View Lock

Section anchor. ^rst-5a3720476f23bd38

Reference anchor: `bpy.types.SpaceView3D.lock_object`. ^rst-ceb5d6b9fa530d43

**Lock to Object**
Lets you select an object to become the point of interest of the viewpoint.
The view will then orbit around, and zoom towards, that object.
This option is not available when viewing the scene through the active camera.

Reference anchor: `bpy.types.SpaceView3D.lock_cursor`. ^rst-cfa678f3890a21c2

**Lock -- To 3D Cursor**
Makes the 3D Cursor the point of interest of the viewpoint.
This option is only available when *Lock to Object* is not active.

Reference anchor: `bpy.types.SpaceView3D.lock_camera`. ^rst-091732c885295f7e

**Lock -- Camera to View**
When looking through a camera, the camera becomes "glued" to the view
and will follow it around as you navigate.
The camera frame will be outlined with a red dashed line.

Reference anchor: `bpy.types.RegionView3D.lock_rotation`. ^rst-1d165b3d9e6e6175

**Lock -- Rotation**
Prevent changes to the orientation and perspective of the 3D Viewport.

**Hint**
If the camera is parented to an object, you can choose to enable
[Camera Parent Lock](../../scene_layout/object/properties/relations.md#^rst-048b645f810612b3)
in the camera's properties. This will cause viewport navigation to transform
the camera's root parent rather than the camera itself.

### 3D Cursor

Section anchor. ^rst-18cdfbfdc5c4598a

Reference anchor: `bpy.types.View3DCursor.location`. ^rst-2f47f6df70cb443e

**Location**
The location of the 3D Cursor.

Reference anchor: `bpy.types.View3DCursor.rotation_quaternion`. ^rst-7d4faacb892765d7

Reference anchor: `bpy.types.View3DCursor.rotation_euler`. ^rst-06df26330636347c

Reference anchor: `#bpy.types.View3DCursor.rotation_axis_angle`. ^rst-6d2a7e9619ec3c0f

**Rotation**
The rotation of the 3D Cursor.

Reference anchor: `bpy.types.View3DCursor.rotation_mode`. ^rst-9c06b327ec14090e

**Rotation Mode**
Method for calculating rotations, additional information can be found
in the [manual's appendix](../../advanced/appendices/rotations.md).

**:Euler:**
Coordinate axes are aligned to the [Euler](../../glossary/index.md#^rst-494d7d2b51944dab) axis,
allowing you to see the discrete XYZ axis underlying the Euler rotation,
as well as possible [Gimbal Lock](../../glossary/index.md#^rst-adba3123d0268ca5).
**:Axis Angle:**
The X, Y, and Z coordinates define a point relative to the object origin.
This point and the origin define an axis around which the W value defines the rotation.
**:Quaternion:**
X, Y, Z and W correspond to the [Quaternion](../../glossary/index.md#^rst-84e3bf87d14aad72) components.

Reference anchor: `bpy.types.SpaceView3D.use_local_collections`. ^rst-a0c8d234c2a20f32

### Collections

Section anchor. ^rst-e1e0986621fb7439

The *Collections* panel shows a list of [collections](../../scene_layout/collections/index.md)
and can be used to control their visibility.
If a collection contains objects, there is a circle to the left of its name.

**Local Collections**
Allows setting collection visibility per viewport rather than globally.

**[icon omitted: hide_off] / [icon omitted: hide_on] Hide in Viewport**
Shows or hides the collection.

You can also "isolate" a collection by clicking its name. This will show the collection
as well as its ancestors and descendants, and hide all other collections.

### Annotations

Section anchor. ^rst-7be7fff98b7c1478

See [Annotations](../../interface/annotate_tool.md) for more information.

## [Animation](animation/index.md)

Section anchor. ^rst-cf73e239e9f18a45

### [Global Transform](animation/copy_global_transform.md)

Section anchor. ^rst-13d7d7d9dafc211f

**Contents**
> Contents option: :hidden:
- [Animation](animation/index.md)

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/sidebar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/sidebar.html)
