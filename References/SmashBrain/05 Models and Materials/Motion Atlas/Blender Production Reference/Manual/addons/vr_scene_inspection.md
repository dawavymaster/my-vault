---
title: "VR Scene Inspection"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: addons/vr_scene_inspection.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/vr_scene_inspection.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/vr_scene_inspection.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# VR Scene Inspection

Section anchor. ^rst-74ef72539ef234c4

The VR (Virtual Reality) Scene Inspection add-on exposes and extends
the native virtual reality features of Blender in the user interface.
The feature set is limited to scene inspection use cases.
More advanced use cases may be enabled through further development inside of Blender.

VR support in Blender is based on the OpenXR specification and requires some set up steps.
These are explained in the [Head-Mounted Displays (HMD)](../getting_started/configuration/hardware.md#^rst-b61d74720e76b705) section.

**Enabling Add-on**
1. Open Blender and go to [Add-ons](../editors/preferences/addons.md) section of the [Preferences](../editors/preferences/index.md).
1. Search "VR Scene Inspection" and check the *Enable Add-on* checkbox.

The VR Scene Inspection add-on interface is located in **3D Viewport → Sidebar → VR tab**.
Its different panels and features are described in the following sections.

## VR Session

Section anchor. ^rst-a5bb5831d6015308

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_vr-session.jpg).
> Figure option: :align: right
> Figure option: :width: 220px
**Start VR Session**
Try to set up a connection to the OpenXR platform to share the viewport with
an [HMD](../getting_started/configuration/hardware.md#^rst-b61d74720e76b705).
**Tracking**
**Positional**
Only track rotational changes of the head, do not allow the HMD
to affect the location of the viewer in virtual space.
**Absolute**
Skip eye offsets that are normally added for placing the viewer
exactly at landmarks. This allows the tracking origin to be defined
independently of the HMD position.
**Use Controller Actions**
Enable default controller actions for viewport navigation,
controller tracking, and haptics.

## View Settings

Section anchor. ^rst-8cdcf5a2b936bebc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_view.jpg).
> Figure option: :align: right
> Figure option: :width: 220px
**Show**
**Floor**
Set visibility of the ground plane in the VR view.
**Annotations**
Set visibility of annotation strokes in the VR view.
**Selection**
Set visibility of selection outlines in the VR view.
**Controllers**
Set visibility of VR motion controllers.
Requires enabling the [Use Controller Actions ](https://docs.blender.org/manual/en/dev/addons/VR%20Session_) option.
**Custom Overlays**
Set visibility of custom operator drawing (e.g. default teleport beam).
**Object Extras**
Set visibility of object extras, including empties, lights, and cameras.
**Object Type Visibility [icon omitted: hide_off]**
Set visibility of objects by type.
**Controller Style**
Preferred visualization of VR motion controllers.
**Clip Start/End**
Clipping values of the VR view, [as in the 3D Viewport](../editors/3dview/sidebar.md#^rst-00c2369efa58345b).
**View Scale**
Scaling factor applied to the VR view for fine adjustments.
**Fly Speed**
Movement speed of the VR view when flying around the scene.

## Location Scouting

Section anchor. ^rst-fc7456a00fb696c9

Location Scouting allows the user to capture camera vantage points and assess the camera lens,
focus, and aperture settings while being immersed within the 3D environment.

### Capturing Shots

Section anchor. ^rst-1053c788b4520ff3

Capturing is done inside the VR session using a virtual
[director's viewfinder ](https://en.wikipedia.org/wiki/Director%27s_viewfinder),
enabled in **Location Scouting → Viewfinder**.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_location-scouting-capture.jpg).
> Figure option: :width: 400px
Capturing a shot - [Scene by Daniel Bystedt ](https://www.blender.org/download/demo-files/#eevee).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_location-scouting-playback.jpg).
> Figure option: :width: 400px
Playing back a shot - [Hallwyl Museum - CC-BY ](https://sketchfab.com/3d-models/the-billiards-room-79615d823a9149069dcd06c20bc9707f).

Using the Viewfinder, the user can control the camera settings, capture shots, and play back shots,
while staying immersed in the VR environment. Once captured, shots can later be converted into
scene cameras or markers during review.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_location-scouting-schematic.jpg).
> Figure option: :width: 750px
VR Location Scouting Viewfinder Controls Diagram

Reference anchor: `viewfinder-live-actions`. ^rst-139803fd5a22e3f5

**Live Mode Actions**
**[icon omitted: view_zoom] Focal Length Control**
Increase / decrease the focal length (zoom) by pre-defined increments.

**[icon omitted: community] Toggle Depth of Field**
Enable / disable Depth of Field, displayed visually within the Viewfinder and stored
in the captured shot.

**[icon omitted: pivot_boundbox] Set Focus Point**
Set the Viewfinder focus point by aiming at the target. The Viewfinder crosshair will
flash blue on successful focus, and red on failure.

**[icon omitted: prop_con] Aperture Control**
Increase / decrease the F-Stop ratio (which defines the amount of blurring) by pre-defined
increments.

Reference anchor: `viewfinder-playback-actions`. ^rst-a95aa84e19ba4677

**Playback Mode Actions**
**[icon omitted: renderlayers] Browse Captured Shots**
Browse captured shots, switching to next / previous capture.

**[icon omitted: outliner_ob_camera] Preview Active Shot in Space**
Enable / disable display of the active capture in VR space as a camera overlay.

**[icon omitted: trash] Delete Active shot**
Delete the active shot. User confirmation is requested before deletion.

### Reviewing Shots

Section anchor. ^rst-7b8a18ec8896ed9d

Reviewing is done from the VR Location Scouting sidebar in the desktop 3D Viewport. From
this panel, users can review shots, create cameras and markers from captured shots, and
modify the VR Viewfinder settings.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_location-scouting-interface.jpg).
> Figure option: :align: right
> Figure option: :width: 220px
**Captured Shots List**
A [list view](../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66).

**[icon omitted: remove] Remove Capture**
Remove the selected capture.

**[icon omitted: outliner_ob_camera] Add Camera from Capture**
Create a new [camera object](../render/cameras.md) from the selected capture.

**[icon omitted: marker] Add Marker from Capture**
Create a new [marker](../animation/markers.md) from the selected capture.

**[icon omitted: tria_up] [icon omitted: tria_down] Browse Captures**
Browse up/down the captured shots list.

**Review VR Captures operator**
This modal operator allows users to interactively review captures from the desktop
3D Viewport.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_location-scouting-review.jpg).
> Figure option: :width: 750px
Reviewing a shot in the desktop 3D Viewport - [Scene by Zhi Wang / Mediastorm + 4DV.ai - CC-BY ](https://www.blender.org/download/demo-files/#geometry-nodes).

Once enabled, the 3D Viewport will be set to the active capture. The user may then browse
and convert captures by either using the Captured Shots List, or the following keyboard controls:

**Table — structured rows**
Table option: :widths: 20 90
**Row 1**
**Column 1:**
**Up**
**Column 2:**
Previous Capture
**Row 2**
**Column 1:**
**Down**
**Column 2:**
Next Capture
**Row 3**
**Column 1:**
**C**
**Column 2:**
Add Camera from Capture
**Row 4**
**Column 1:**
**M**
**Column 2:**
Add Marker from Capture
**Row 5**
**Column 1:**
**Esc**/**RMB**
**Column 2:**
Exit Review

This operator is non-blocking. Clicking the **Exit Review** button or leaving
the active 3D Viewport area will cause it to exit.

### VR Viewfinder Settings

Section anchor. ^rst-a3bbb3be35fc5e67

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_location-scouting-interface-viewfinder.jpg).
> Figure option: :align: right
> Figure option: :width: 220px
**Hand**
The hand on which the Viewfinder is displayed. This setting can also be changed directly
from within the VR Session via controller **Thumbstick Click**.
**Scale**
Visual height / width size scale of the Viewfinder.
**Display Crosshair**
Whether to display the Viewfinder aiming crosshair, also used for the
**Set Focus Point** [Viewfinder Live Action](vr_scene_inspection.md#^rst-139803fd5a22e3f5) feedback.
**Passepartout**
Controls the darkened overlay shown outside the captured frame, similar to the camera
object [passepartout](../render/cameras.md#^rst-ff1ead09549cd576) overlay setting.

**Overscan**
Border size of the darkened passepartout overlay.
**Opacity**
Opacity of the darkened passepartout overlay.

## Landmarks

Section anchor. ^rst-60f4876805e783cf

Landmarks are used to store reusable base poses (position and rotation) for the viewer in the virtual space.
In addition, a base viewer reference scale can be set for landmarks of types Custom Object and Custom Pose.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_landmarks.jpg).
> Figure option: :align: right
> Figure option: :width: 220px
**Landmark List**
A [list view](../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66).

The selected landmark defines which landmark's settings are shown below the list.
Changing the selected landmark does not have an influence on the VR view.

**[icon omitted: radiobut_on] Activate VR Landmark**
Activates a landmark, making it change the base pose of the VR view.

**[icon omitted: add] Add VR Landmark**
Create a landmark.

**[icon omitted: remove] Remove VR Landmark**
Delete the selected landmark.

**[icon omitted: plus] Add from Session**
Create a landmark from the viewer pose of the running VR session.

**[icon omitted: downarrow_hlt] Landmark Controls**
**Add Camera and VR Landmark from Session**
Create a new camera and landmark from the viewer pose of the running VR session.
**Add Landmark from Camera**
Add a new landmark from the active camera object.
**Update Custom Landmark**
Update the selected landmark from the current VR viewer pose.
**Cursor to Landmark**
Move the 3D Cursor to the selected landmark.
**Scene Camera to Landmark**
Position the scene camera at the selected landmark.
**Camera from Landmark**
Create a new camera from the selected landmark.

**Type**
**:Scene Camera:**
Follow the scene's [active camera](../scene_layout/scene/properties.md#^rst-a94d225794a0e35d)
to define the base pose of the viewer.
**:Custom Object:**
Set an arbitrary object to define the base pose of the viewer.
**:Custom Pose:**
Manually define a position and rotation to use as the base pose of the viewer.

## Action Maps

Section anchor. ^rst-f50cb5b29806e557

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_action-maps.jpg).
> Figure option: :align: right
> Figure option: :width: 220px
**Gamepad**
Use input from a gamepad (Microsoft Xbox Controller) instead of motion controllers for
VR actions such as viewport navigation.
**Extensions**
Enable additional controller bindings to ensure correct input-to-action mappings.
Note that a given extension may not be supported by all
[VR platforms](../getting_started/configuration/hardware.md#^rst-b61d74720e76b705).

**HP Reverb G2**
Enable bindings for the HP Reverb G2 controllers.
**HTC Vive Cosmos**
Enable bindings for the HTC Vive Cosmos controllers.
**HTC Vive Focus**
Enable bindings for the HTC Vive Focus 3 controllers.
**Huawei**
Enable bindings for the Huawei controllers.

## Viewport Feedback

Section anchor. ^rst-775e03851b6032da

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_viewport-feedback.jpg).
> Figure option: :align: right
> Figure option: :width: 220px
**Show VR Camera**
Draw an indicator of the current VR viewer pose (location and rotation in the virtual space)
in the current 3D Viewport.
**Show VR Controllers**
Draw indicators of tracked VR motion controllers in the current 3D Viewport.
Requires enabling the [Use Controller Actions ](https://docs.blender.org/manual/en/dev/addons/VR%20Session_) option.
**Show Location Scouting Captures**
Draw [Location Scouting](vr_scene_inspection.md#^rst-fc7456a00fb696c9) capture indicators in the current 3D Viewport. The active
capture is highlighted.
**Show Landmarks**
Draw [Landmarks](vr_scene_inspection.md#^rst-60f4876805e783cf) indicators in the current 3D Viewport.
**Mirror VR Session**
Make the current 3D Viewport follow the perspective of the VR view.

## Preferences

Section anchor. ^rst-a84b2d4a6c45797e

Located in **Preferences → Navigation → VR Navigation**, the VR Navigation settings only appear
when the add-on is enabled.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_3d-view_vr-scene-inspection_preferences.jpg).
> Figure option: :width: 80%
**Vignette Intensity**
Adjusts the strength of the vignette effect applied during camera movement.
**Turn Speed**
Controls how quickly the camera rotates during continuous turning.
**Turn Amount**
Sets the rotation angle applied per step when using snap turning.
**Snap Turn**
Toggles between smooth (continuous) and snap (discrete) camera turning.
**Invert Rotation**
Reverses the direction of camera rotation controls.

**UI reference**
:Category: 3D View
:Description: Explore the 3D scene using virtual reality glasses (head-mounted displays).
:Location: **3D Viewport → Sidebar → VR tab**
:File: viewport_vr_preview folder
:Author: Julian Eisel, Sebastian Koenig, Peter Kim, Jonas Holzman
:Maintainer: Jonas Holzman
:License: GPL
- :Support Level: Official
- :Note: This add-on is bundled with Blender.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/vr_scene_inspection.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/addons/vr_scene_inspection.html)
