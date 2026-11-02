---
title: "Workspaces"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/window_system/workspaces.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/workspaces.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/workspaces.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.ops.workspace`. ^rst-67a64e86b04f3efe

Reference anchor: `bpy.types.Window.workspace`. ^rst-f4b7d03e909edbbf

# Workspaces

Section anchor. ^rst-0680ff44263ecf2f

Workspaces are essentially predefined window layouts.
Each Workspace consists of a set of [Areas](areas.md)
containing [Editors](../../editors/index.md), and is geared towards a specific task such as
modeling, animating, or scripting. You'll typically switch between
multiple Workspaces while working on a project.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_workspaces_screen.png).
> Figure option: :align: center
Workspaces are located at the Topbar.

Reference anchor: `workspaces-controls`. ^rst-367c665edd9ddef6

## Controls

Section anchor. ^rst-165356a915cf72c4

**Tabs**
Click on the tabs to switch between workspaces.
Double-click a tab to rename the workspace.

Reference anchor: `bpy.ops.workspace.add`. ^rst-dced59e1df87b4ef

**[icon omitted: add] Add Workspace**
Adds a new workspace from a predefined template (e.g. *Modeling*, *Sculpting*, *Compositing*).

### Context Menu **RMB**
Reference anchor: `bpy.ops.workspace.duplicate`. ^rst-b0b12bcea6433ef9

**Duplicate**
Makes a copy of the selected workspace, including its screen layout and editors.

Reference anchor: `bpy.ops.workspace.delete`. ^rst-0a747a6ba6d0985f

**Delete**
Deletes the selected workspace.
If it is the last workspace, it cannot be removed.

Reference anchor: `bpy.ops.workspace.reorder_to_front`. ^rst-2ed0b505a5d9fc9b

Reference anchor: `bpy.ops.workspace.reorder_to_back`. ^rst-63850f2bc08758e0

**Reorder to Front/Back**
Moves the workspace tab to the first (front) or last (back) position in the tab list.

Reference anchor: `bpy.ops.screen.workspace_cycle`. ^rst-0cdfa58ffb577ee7

**Previous Workspace **Ctrl-PageUp****
Activates the workspace immediately to the left of the current one.

**Next Workspace **Ctrl-PageDown****
Activates the workspace immediately to the right of the current one.

Reference anchor: `bpy.ops.workspace.delete_all_others`. ^rst-ebaa80b8f31a0c03

**Delete Other Workspaces**
Removes all workspaces except the one that was right-clicked on.

## Default Workspaces

Section anchor. ^rst-1f96014c3865e6f7

Blender's default startup shows the "Layout" workspace in the main area.
This workspace is a general workspace to preview your scene
and contains the following Editors:

- [3D Viewport](../../editors/3dview/introduction.md) on top left.
- [Outliner](../../editors/outliner/introduction.md) on top right.
- [Properties](../../editors/properties_editor.md) on bottom right.
- [Timeline](../../editors/timeline.md) on bottom left.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_window-system_workspaces_layout.png).
> Figure option: :align: center
Blender's 'Layout' Workspace with four editors.

3D Viewport (yellow), Outliner (green), Properties (blue) and Timeline (red).

Blender also has several other workspaces added by default:

- :Modeling: For modification of geometry by modeling tools.
- :Sculpting: For modification of meshes by sculpting tools.
- :UV Editing: For mapping of image texture coordinates to 3D surfaces.
- :Texture Paint: For coloring image textures in the 3D Viewport.
- :Shading: For specifying material properties for rendering.
- :Animation: For making properties of objects dependent on time.
- :Rendering: For viewing and analyzing rendering results.
- :Compositing: For combining and post-processing of images and rendering information.
- :Geometry Nodes: For procedural modeling using [Geometry Nodes](../../modeling/geometry_nodes/index.md).
- :Scripting: For interacting with Blender's Python API and writing scripts.

### Additional Workspaces

Section anchor. ^rst-07bddc428f4d3969

Blender has a couple additional Workspaces to choose from when adding a new Workspace:

### 2D Animation
:2D Animation: General workspace to work with Grease Pencil.
:2D Full Canvas: Similar to "2D Animation" but contains a larger canvas.

### VFX
- :Masking: For creating 2D masks for compositing or video editing.
- :Motion Tracking: For calculating camera motion and stabilizing video footage.

### Video Editing
- :Video Editing: For sequencing together media into one video.
- :Rendering: For rendering out video sequences.
- :Compositing: For making procedural node effects that can be applied to video sequences.

See [Video Editing Workspaces](../../video_editing/workspaces.md) for more detailed information.

## Save and Override

Section anchor. ^rst-842224d68d71cdba

The workspaces are saved in the blend-file.
When you open a file, enabling [Load UI](../../files/blend/open_save.md#^rst-7886f2cf16dfa641) in the File Browser indicates that Blender should
use the file's screen layout rather than the current one.

A custom set of workspaces can be saved as a part of the [Defaults](../../getting_started/configuration/defaults.md).

Reference anchor: `workspace-settings`. ^rst-059168902f853f1b

## Workspace Settings

Section anchor. ^rst-4e2b98f5666d251b

**UI reference**
:Editor:    [Properties Editor](../../editors/properties_editor.md)
:Panel:     **Tool tab → Workspace**
Reference anchor: `bpy.types.WorkSpace.use_pin_scene`. ^rst-1aec7dca1a0601b7

**Pin Scene**
When enabled, the current workspace will remember the currently selected scene.
Then, whenever you activate the workspace, it'll automatically switch back to that scene.

Reference anchor: `bpy.types.WorkSpace.object_mode`. ^rst-5efc9f21b4866712

**Mode**
Switch to this [Mode](../../editors/3dview/modes.md) when activating the workspace.

Reference anchor: `bpy.types.WorkSpace.sequencer_scene`. ^rst-5b2fac20cd4987e4

**Sequencer Scene**
The scene containing the edit that is used by the video sequence editor.
See [Sequencer Scene](../../video_editing/sequencer_scene.md).

Reference anchor: `bpy.types.WorkSpace.use_scene_time_sync`. ^rst-02f2b67cb70f8e72

**Sync Scene Time**
Sync the active scene and time based on the current
[scene strip](../../video_editing/edit/montage/strips/scene.md#^rst-72b4f98248c784ef) in the video sequence editor.
See [Sequencer Scene](../../video_editing/sequencer_scene.md).

Reference anchor: `bpy.ops.wm.owner_enable`. ^rst-e9faf14eaab9456f

Reference anchor: `bpy.ops.wm.owner_disable`. ^rst-70bf7a39dbed2691

Reference anchor: `bpy.types.WorkSpace.use_filter_by_owner`. ^rst-0cd5a3dffe01a972

**Filter Add-ons**
Determines which [add-ons](../../addons/index.md) are enabled in the active workspace.
When unchecked, the global add-ons will be used.
When checked, you can enable individual add-ons in the list below.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/window_system/workspaces.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/window_system/workspaces.html)
