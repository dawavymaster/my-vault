---
title: "Viewport Gizmos"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/display/gizmo.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/gizmo.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/gizmo.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Viewport Gizmos

Section anchor. ^rst-c6e56a1214e5c907

**UI reference**
:Mode:      All Modes
:Location:  **Header → Gizmos**
Reference anchor: `bpy.types.SpaceView3D.show_gizmo`. ^rst-7c1f54796991add7

Clicking [icon omitted: gizmo] (Show Gizmos) toggles all gizmos in the 3D Viewport.
The drop-down button displays a popover with more detailed settings,
which are described below.

## Viewport Gizmos

Section anchor. ^rst-2dda5422750d177c

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_navigate`. ^rst-3868baf410e4246c

**Navigate**
Enable/disable the [navigation gizmo](../navigate/introduction.md#^rst-ebbf9430503b87e9).

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_tool`. ^rst-c489b8f26b03e7f6

**Active Tool**
Enable/disable the gizmo of the active tool.

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_context`. ^rst-aa03634977113e6c

**Active Object**
Enable/disable the Object Gizmos for the active element (see below).

## Object Gizmos

Section anchor. ^rst-14c74dd758990b55

Object Gizmos allow mouse-controlled translation, rotation and scaling in the 3D Viewport.
While they're called "object" gizmos in the popover, they also apply to other transformable
elements such as mesh vertices.

There is a separate gizmo for each operation.
Each gizmo can be used separately or in combination with the others.

A gizmo always has three color-coded axes: X (red), Y (green), and Z (blue).
You can drag an axis with **LMB** to transform along it. The Move and Scale gizmos
additionally have small colored squares for transforming along two axes in one go.

Various modifier keys can be used:

- Holding **Ctrl** at any time will toggle [snapping](../controls/snapping.md)
and also make rotation and scaling work in coarse increments.
- Holding **Shift** *after* pressing **LMB** will do the opposite of the above, "slowing down"
the transformation relative to mouse movement to allow finer adjustments.
- Holding **Shift** *before* pressing **LMB** will perform the transformation in the plane
that's perpendicular to the clicked axis. See [view3d-transform-plane-lock](../../../scene_layout/object/editing/transform/control/axis_locking.md#^rst-bad83e55bced5e4b).

The Gizmos popover has the following settings for object gizmos:

**Orientation**
The orientation to use for the gizmo. *Default* means to use the viewport's
[Transform Orientation](../controls/orientation.md).
The other options override it.

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_object_translate`. ^rst-480b5ae896c17342

**Move**
Show the gizmo to control the location.
Dragging the small white circle allows free movement in the viewing plane.

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_object_rotate`. ^rst-6ddbaead61305563

**Rotate**
Show the gizmo to control the rotation.
Dragging the large white circle allows rotation around the viewing direction.
Dragging the translucent white disc within that circle (only visible when
hovering over the gizmo) allows [trackball rotation](../../../scene_layout/object/editing/transform/rotate.md#^rst-3d18a49cabbd59be).

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_object_scale`. ^rst-b1e96a8e54990b9c

**Scale**
Show the gizmo to control the scale.
Dragging the area between the small and large white circles scales along all three axes.

The latter three options are also available in a pie menu
if you have the *Grave Accent / Tilde Action* in the
[Keymap Preferences](../../preferences/keymap.md) set to *Gizmos*.

**Note**
If you're using a tool that's tied to a particular gizmo setup (the *Move*, *Rotate*,
*Scale* and *Transform* tools), the Move/Rotate/Scale checkboxes won't have any effect.

**Table — structured rows**
Table option: :widths: 1 1 1 1
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_display_gizmo_options-translate.png).
Move.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_display_gizmo_options-rotate.png).
Rotate.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_display_gizmo_options-scale.png).
Scale.

**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_display_gizmo_options-all.png).
Combination.

**See also**
The [Gizmo Preferences](../../preferences/viewport.md#^rst-4b628ae85e1e8abf).

## Empty

Section anchor. ^rst-fe93039869a8a76d

Gizmo settings for [empties](../../../modeling/empties.md).

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_empty_image`. ^rst-9c17e3cca50ae649

**Image**
Show the gizmo to adjust the image size and position.

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_empty_force_field`. ^rst-9800ae0fae64f38f

**Force Field**
Show the gizmo to adjust the [force field](../../../physics/forces/force_fields/introduction.md).

## Light

Section anchor. ^rst-563ecfbdda4b0566

Gizmo settings for [lights](../../../render/lights/light_object.md).

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_light_size`. ^rst-16e6e0feec63958a

**Size**
Show the gizmo to adjust the Spot Size of spotlights.

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_light_look_at`. ^rst-086d50c4e65e499f

**Look At**
Show the gizmo to adjust the direction of lights.

## Camera

Section anchor. ^rst-2d353b2dfcb7f910

Gizmo settings for [cameras](../../../render/cameras.md).

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_camera_lens`. ^rst-bc5a9ff211019746

**Lens**
Show the gizmo to adjust the focal length (for Perspective cameras)
or orthographic scale (for Orthographic cameras).

Reference anchor: `bpy.types.SpaceView3D.show_gizmo_camera_dof_distance`. ^rst-e142f44e39579cf0

**Focus Distance**
Enable the gizmo for adjusting the camera's [bpy.types.CameraDOFSettings.focus_distance](../../../render/cameras.md#^rst-fbe2ff96d0681ba0).
To see this gizmo, you must also enable [bpy.types.Camera.show_limits](../../../render/cameras.md#^rst-f15b1c594fa20799)
in the camera's viewport display properties.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/display/gizmo.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/display/gizmo.html)
