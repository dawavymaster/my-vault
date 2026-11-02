---
title: "Camera View"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/navigate/camera_view.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/camera_view.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/camera_view.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `3dview-camera-navigate`. ^rst-48810ab1cbc6ee5e

# Camera View

Section anchor. ^rst-239a8f0842c893d0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_navigate_camera-view_example.png).
Demonstration of camera view.

The Camera View shows the scene from the active camera's viewpoint.
It can be used to compose shots and preview how the scene will appear when rendered.
The rendered image contains everything within the camera frame, indicated by a dashed outline.

**See also**
[Camera Settings](../../../render/cameras.md) for details on how camera settings
affect the viewport display and rendering.

**Hint**
While in Camera View, the camera can be selected by clicking its dashed frame,
provided the camera object is not hidden.

Reference anchor: `bpy.ops.view3d.view_camera`. ^rst-c2b8cfa5cd7f00cc

## Viewing the Active Camera

Section anchor. ^rst-b926c8e8e2fa1893

**UI reference**
:Mode:      All Modes
:Menu:      **View → Cameras → Active Camera**,
**View → Viewpoint → Camera**
- :Shortcut:  **Numpad0**

Switches the viewport to the active camera's view.
Press **Numpad0** again to return to the previous viewport perspective.

Reference anchor: `bpy.ops.view3d.object_as_camera`. ^rst-3a15019624c1cc19

## Setting the Active Camera

Section anchor. ^rst-de94ce3489b8b615

**UI reference**
:Mode:      Object Mode
:Menu:      **View → Cameras → Set Active Object as Camera**
:Shortcut:  **Ctrl-Numpad0**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_navigate_camera-view_cameras.png).
Active camera (left) displayed with a solid triangle above it.

Sets the selected object as the active camera and switches to Camera View.

The active camera determines the viewpoint used for rendering and when entering
Camera View. It can also be assigned in the *Scene* tab of the
[Properties](../../properties_editor.md).

**Note**
The active camera is normally defined at the scene level and shared across
all 3D Viewports. However, a different camera can be assigned to an individual
viewport using [Local Camera](../sidebar.md#^rst-37f45ebbacd4a8a5).

### Animated Camera Switching

Section anchor. ^rst-b8520f347535045e

A scene can contain multiple cameras, which can be bound to specific frames
to create cuts between different viewpoints during an animation.

See [Animating Cameras](../../../animation/markers.md#^rst-1e5c9ca88f95bf65).

Reference anchor: `bpy.ops.view3d.view_center_camera`. ^rst-5830c11b615fbffd

## Frame Camera Bounds

Section anchor. ^rst-4c992f0ac683b485

**UI reference**
:Mode:      All Modes
:Menu:      **View → Cameras → Frame Camera Bounds**
:Shortcut:  **Home**
Centers the camera frame in the 3D Viewport and adjusts its size
to fit within the available area.

Reference anchor: `bpy.ops.view3d.zoom_camera_1_to_1`. ^rst-e0ce748ba1c35b53

## Zoom Camera 1:1

Section anchor. ^rst-af2d1af95cb3152b

**UI reference**
:Mode:      All Modes
:Menu:      **View → Navigation → Zoom Camera 1:1**
Zooms the camera frame so that its displayed dimensions match the output resolution
in pixels. This allows previewing objects at their rendered size.

## Camera View Roll

Section anchor. ^rst-c4c301d0dcc35fa3

The Camera View has its own roll, independent of the regular viewport's orientation.
This allows the camera frame to be tilted within the viewport without changing
the camera object's rotation or the rendered image.

Use **Shift-Numpad4** or **Shift-Numpad6** to roll the view
clockwise or counterclockwise.

The Camera View and regular viewport maintain separate roll values.
Switching between them restores their respective orientations.

This is different from rotating the camera object around its local Z axis,
which changes the orientation of the camera itself and affects the rendered image.

**See also**
[Roll](navigation.md#^rst-7cfa1495195be728) for more information about viewport
rolling and its configurable rotation increment.

## Camera View Flip

Section anchor. ^rst-e994f384bb345f23

The Camera View can be flipped horizontally to display a mirrored version
of the composition. This can help identify visual imbalances or asymmetry
that may be less noticeable in the original orientation.

Use [Flip View](navigation.md#^rst-36d98dbb1e98dea5) to toggle the mirrored view.

Flipping the view only affects the viewport display.
It does not change the camera object's transform or the rendered image.

## Camera Positioning

Section anchor. ^rst-c9a448b67e44e873

There are several ways to position and orient a camera in a scene.
These methods allow aligning the camera with the viewport, navigating
while controlling the camera, or performing traditional camera movements
such as rolling, panning, and tracking.

**Hint**
The active camera can be any object assigned as the scene camera.
These techniques can also be used to position and aim other objects,
such as lights.

### Align Active Camera to View

Section anchor. ^rst-11c196b891d2f990

See [Align Active Camera to View](align.md#^rst-c166bb8b06f25450).

Aligns the active camera with the current viewport perspective,
matching its position and orientation.

This is useful for composing a shot using standard viewport navigation
before placing the camera at that viewpoint.

### Camera Navigation

Section anchor. ^rst-8675d90ee0b7c81d

Enable [Lock Camera to View](../sidebar.md#^rst-091732c885295f7e)
and enter Camera View using **Numpad0**.

When enabled, viewport navigation moves and rotates the camera object
instead of navigating independently of it.

The option can also be toggled using the navigation gizmo while in Camera View.

**Note**
Without *Lock Camera to View*, navigating within Camera View can change
how the camera frame is displayed without changing the camera object.
These viewport adjustments do not affect the rendered image.

**See also**
[Fly/Walk Navigation](walk_fly.md#^rst-dfb50a324a3d29c3) provides first-person
navigation that can also be used to position the active camera.

### Roll, Pan, Dolly, and Track

Section anchor. ^rst-013438388b4305e8

The camera can be positioned using standard object transform operators.
First select the camera and enter Camera View to see the results interactively.

**Roll**
Rotates the camera around its local Z axis, tilting the composition
without changing its viewing direction.

Press **R** to rotate the camera while in Camera View,
or **R**, then **Z** twice to explicitly constrain rotation
to the camera's local Z axis.

**Vertical Pan or Pitch**
Rotates the camera around its local X axis, changing its viewing direction
upward or downward.

Press **R**, then **X** twice.

**Horizontal Pan or Yaw**
Rotates the camera around its local Y axis, changing its viewing direction
left or right.

Press **R**, then **Y** twice.

**Dolly**
Moves the camera forward or backward along its viewing direction.

Press **G**, then **MMB**, or **G**, then **Z** twice
to constrain movement to the camera's local Z axis.

**Sideways Tracking**
Moves the camera horizontally or vertically without changing its orientation.

Press **G** and move the mouse.
Use **X** or **Y** twice to constrain movement to the corresponding
local axis.

**Tip**
Pressing an axis key twice constrains a transformation to the object's
local axis instead of the global axis.

See [Axis Locking](../../../scene_layout/object/editing/transform/control/axis_locking.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/navigate/camera_view.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/navigate/camera_view.html)
