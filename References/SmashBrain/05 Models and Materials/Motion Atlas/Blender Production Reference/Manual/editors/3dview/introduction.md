---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Editors; 3D Viewport
# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

The 3D Viewport is used to interact with the 3D scene for a variety of purposes,
such as modeling, animating, texture painting, etc.

## Header Region

Section anchor. ^rst-164325c400c25ce0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_introduction_3d-view-header-object-mode.png).
Object Mode header.

The header contains various menus and controls based on
the current [mode](modes.md).
Its items are split into three groups:

### Mode & Menus

Section anchor. ^rst-673225457a23be33

**Mode **Ctrl-Tab****
The 3D Viewport has several [modes](modes.md)
used for editing different kinds of data. For example, the default Object Mode
would let you place a character in the scene, while Pose Mode would allow
you to pose it.

The shortcut **Ctrl-Tab** brings up a pie menu for quick mode switching.
If you have an [Armature](../../animation/armatures/introduction.md) selected,
it'll instead switch between Object Mode and Pose Mode.

Pressing **Tab** will switch between Object Mode and Edit Mode for objects
that support it.

**View**
This menu offers tools for [navigating](navigate/introduction.md) in 3D space.

The other menus depend on the current mode, Object Mode menus listed below:

**Select**
Contains tools for [selecting](../../scene_layout/object/selecting.md#^rst-deebdb3ef97d5d10) objects.
**Add **Shift-A****
Contains a list of different [objects types](../../scene_layout/object/types.md#^rst-9f60aa5e1de1deed) that can be added to the scene.
**Object**
Contains tools for operating on [objects](../../scene_layout/object/editing/transform/introduction.md),
such as duplicating them. A subset of these tools can also be accessed by right-clicking
in the 3D Viewport.

### Transform Controls

Section anchor. ^rst-d8feef34c3c63dc0

**Transform Orientation **Comma****
Used to change the [Transform Orientation](controls/orientation.md),
which affects the rotation of the transform gizmo.
**Pivot Point **Period****
Used to change the [Pivot Point](controls/pivot_point/index.md),
which affects the location of the transform gizmo.
**Snapping **Shift-Tab****
Offers options for [snapping](controls/snapping.md) items
to others that are nearby. You can hold **Ctrl** to toggle snapping on/off temporarily
(as long as the key is held).
**Proportional Editing **O****
Used to smoothly transform unselected items that are near the selected ones.
See [Proportional Editing](controls/proportional_editing.md).

### Display & Shading

Section anchor. ^rst-571c018fce2e340d

**Object Type Visibility**
Change which types of objects are visible/selectable in the 3D Viewport.
See [Object Type Visibility](display/visibility.md).
**Viewport Gizmos**
Change how [gizmos](display/gizmo.md) are
displayed in the 3D Viewport.
**Viewport Overlays**
Change how [overlays](display/overlays.md) are
displayed in the 3D Viewport.

Reference anchor: `bpy.ops.view3d.toggle_xray`. ^rst-1e9c1d32d539178b

**Toggle X-Ray **Alt-Z****
Make the whole scene transparent, allowing you to see and select items that would otherwise be occluded.
This is a shortcut to the [X-Ray](display/shading.md#^rst-57500da9323c6f80)
option which can be found inside the Viewport Shading popover (see below).

In Pose Mode, this same button controls a different setting with its own separate on/off state.
Rather than making the scene transparent, it shows the armature in front of any geometry.

**Viewport Shading**
Change the [shading](display/shading.md) of the 3D Viewport.

## Toolbar Region

Section anchor. ^rst-67b4421f88ea1a34

The Toolbar contains tools depending on the current mode
(for example, modeling tools in *Edit Mode*, brush tools in *Sculpt Mode*...).

See [Tools](toolbar/index.md) for more information.

## Sidebar Region

Section anchor. ^rst-66b41ce52d4b5bd2

The Sidebar region contains properties of the active object and tool,
as well as of the viewport itself.

See [Sidebar](sidebar.md) for more information.

## Asset Shelf Region

Section anchor. ^rst-8a22c0cb033d3d1f

Depending on the current mode, the asset shelf may be available, providing quick access to assets
for this specific mode (for example pose assets in *Pose Mode*, brush assets in *Sculpt Mode*).

See [ui-region-asset_shelf](../../interface/window_system/regions.md#^rst-4ae633f2a64f9d9e) for more information.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/introduction.html)
