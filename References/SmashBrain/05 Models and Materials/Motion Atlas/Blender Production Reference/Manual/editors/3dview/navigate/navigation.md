---
title: "Navigation"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/navigate/navigation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/navigation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/navigation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Navigation

Section anchor. ^rst-8feafd4adef5e3bd

Reference anchor: `bpy.ops.view3d.view_orbit`. ^rst-e744b14b00be9caa

## Orbit

Section anchor. ^rst-f7bb97f302ae7565

**UI reference**
:Mode:      All modes
:Menu:      **View → Navigation → Orbit**
:Shortcut:  **MMB**, **Numpad2**, **Numpad4**, **Numpad6**, **Numpad8**.
Rotate the view around the point of interest by clicking and dragging
**MMB** on the viewport's area.

**RMB** cancels the orbit operation.

The **Alt** key has several effects on orbiting:

- Clicking a point with **Alt-MMB** will make it the point of interest:
it becomes the central point which the view orbits around.
- Holding **Alt** and then dragging with **MMB** in a certain direction
will [align](viewpoint.md) the view to an axis
and make it orthographic.
- Dragging with **MMB** and then holding **Alt**
will perform an orbit while also snapping to the world axes,
as well as the diagonals between them.

To change the viewing angle in discrete steps, use **Numpad8** and **Numpad2**
to go up and down, or **Numpad4** and **Numpad6** for left and right.
You can also press **Numpad9** to switch to the opposite side of the view
(rotates the camera 180° around the Z axis).

**See also**
- [Orbit Style Preference](../../preferences/navigation.md#^rst-31b34bb984bb4e52)
- [Auto-Perspective Preference](../../preferences/navigation.md#^rst-73cf0f4de5744dcd)

Reference anchor: `bpy.ops.view3d.view_roll`. ^rst-7cfa1495195be728

## Roll

Section anchor. ^rst-13d79d483085658a

**UI reference**
:Mode:      All Modes
:Menu:      **View → Navigation → Roll Left/Right**
:Shortcut:  **Shift-Numpad4**, **Shift-Numpad6**
Rotates the 3D Viewport around its viewing direction, tilting the view
clockwise or counterclockwise without changing the direction it faces.

Unlike [Orbit](navigation.md#^rst-e744b14b00be9caa), which changes the viewing direction,
rolling rotates the view around its viewing axis.

Use **Shift-Numpad4** and **Shift-Numpad6** to roll the view in opposite directions.
Each key press rotates the view by a discrete angle, configured by the
[Rotation Angle](../../preferences/navigation.md#^rst-44daa8960e8a6c75) preference.

The regular viewport and [Camera View](camera_view.md#^rst-48810ab1cbc6ee5e) maintain
separate roll values. Rolling the view in one mode does not change the stored
roll of the other. Switching between these views restores their respective orientations.

**Note**
In Camera View, rolling changes the displayed orientation of the camera frame
without changing the camera object's rotation. This is different from rotating
the camera around its local Z axis, which changes the camera's orientation
and affects the rendered image.

Reference anchor: `bpy.ops.view3d.view_roll_set`. ^rst-aaf8ca79ac6ee7a3

## Reset Roll

Section anchor. ^rst-b406ff4a8f3610e1

**UI reference**
:Mode:      All Modes
:Menu:      **View → Navigation → Reset Roll**
Resets the roll of the 3D Viewport, removing any tilt around the viewing direction
without changing the direction the view faces.

When in [Camera View](camera_view.md#^rst-48810ab1cbc6ee5e), this operator resets
the camera view's roll instead of the regular viewport's roll.
These roll values are stored separately, so resetting one does not affect the other.

Reference anchor: `bpy.ops.view3d.view_flip`. ^rst-36d98dbb1e98dea5

## Flip View

Section anchor. ^rst-18f0645e4259f8af

**UI reference**
:Mode:      Camera View
:Menu:      **View → Navigation → Flip View**
Flips the Camera View horizontally, displaying a mirrored view of the scene.

This is useful for evaluating a composition from a different perspective,
making it easier to identify asymmetry or visual imbalances.

The flip only affects the viewport display. It does not change the camera
object's transform or the rendered image.

Use the operator again to restore the original orientation.

Reference anchor: `bpy.ops.view3d.view_pan`. ^rst-1e9ae0592fa66e96

## Pan

Section anchor. ^rst-69210392d609e2b3

**UI reference**
:Mode:      All modes
:Menu:      **View → Navigation → Pan**
:Shortcut:  **Shift-MMB**, **Ctrl-Numpad2**, **Ctrl-Numpad4**,
**Ctrl-Numpad6**, **Ctrl-Numpad8**

Pans the 3D Viewport by moving the view left, right, up, or down without rotating it.
This is useful for repositioning your view without changing orientation.

- **Shift-MMB** -- Pan the view freely by dragging the mouse.
- **Shift-WheelUp** / **Shift-WheelDown** -- Pan the view vertically.
- **Shift-WheelLeft** / **Shift-WheelRight** -- Pan the view horizontally.
- **Ctrl-Numpad8** / **Ctrl-Numpad2** -- Pan the view up/down in fixed steps.
- **Ctrl-Numpad4** / **Ctrl-Numpad6** -- Pan the view left/right in fixed steps.

Reference anchor: `bpy.ops.view3d.zoom`. ^rst-f0a292c24a549f2b

## Zoom In/Out

Section anchor. ^rst-5b3953845eb71fc0

**UI reference**
:Mode:      All modes
:Menu:      **View → Navigation → Zoom In/Out**
:Shortcut:  **Ctrl-MMB**, **Wheel**, **NumpadPlus**, **NumpadMinus**
Moves the view closer to, or further away from, the point of interest.
You can zoom in and out by rolling the **Wheel** or dragging with **Ctrl-MMB**.
To zoom with discrete steps, use the hotkeys **NumpadPlus** and **NumpadMinus**.

**Hint**
If you get lost in 3D space (which is not uncommon),
[bpy.ops.view3d.view_all](navigation.md#^rst-697b1671e098cd64) and [bpy.ops.view3d.view_selected](navigation.md#^rst-278fa90d9c9ec8a6)
can be used to show the contents of your scene.

**RMB** cancels the zoom operation.

Reference anchor: `bpy.ops.view3d.zoom_border`. ^rst-ded072aa8db6802a

## Zoom Region

Section anchor. ^rst-23c02f10613d9acc

**UI reference**
:Mode:      All modes
:Menu:      **View → Navigation → Zoom Region...**
:Shortcut:  **Shift-B**
The *Zoom Region* tool allows you to specify a rectangular region
by dragging with **LMB**. The view will then zoom in on this region.

You can also drag with **MMB** to zoom out instead.

Reference anchor: `bpy.ops.view3d.dolly`. ^rst-14c301514bfddcef

## Dolly View

Section anchor. ^rst-0291511dd6ba8512

**UI reference**
:Mode:      All modes
:Menu:      **View → Navigation → Dolly View...**
:Shortcut:  **Shift-Ctrl-MMB**
In most cases it's sufficient to zoom the view to get a closer look at something.
However, zooming only gets you up to the point of interest and no further.
If you hit this point where zooming no longer works, you can instead Dolly
by holding **Shift-Ctrl** and dragging up or down with **MMB**.
This will move the point of interest (and the view along with it).

**RMB** cancels the dolly operation.

**Hint**
Dolly changes orthographic views to a perspective projection.

This is done because dolly doesn't work well with an orthographic projection because *moving* forwards/backwards
with an orthographic projection doesn't have the effect of zooming.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/navigation.rst#L204).

Reference anchor: `bpy.ops.view3d.view_all`. ^rst-697b1671e098cd64

## Frame All

Section anchor. ^rst-030e180379e2b88c

**UI reference**
:Mode:      All modes
:Menu:      **View → Frame All**
:Shortcut:  **Home**
Changes the view so that you can see all objects.

Reference anchor: `bpy.ops.view3d.view_selected`. ^rst-278fa90d9c9ec8a6

## Frame Selected

Section anchor. ^rst-f941e94d2bcfe45b

**UI reference**
:Mode:      Object, Edit, Pose
:Menu:      **View → Frame Selected**
:Shortcut:  **NumpadPeriod**
Changes the view so that you can see the selected object(s).

## Frame Last Stroke

Section anchor. ^rst-e6762f9908adadeb

**UI reference**
:Mode:      Texture Paint, Vertex Paint, Weight Paint, Sculpt
:Menu:      **View → Frame Last Stroke**
:Shortcut:  **NumpadPeriod**
Centers the view on the region of the last brush stroke.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/navigation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/navigate/navigation.html)
