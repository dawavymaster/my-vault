---
title: Customize the camera — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: workspace/camera/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/camera/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Customize the camera

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/camera/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Roblox's built-in camera powers a default **third person** mode and an optional **first person** mode, so you don't need to build your own following camera. For more customized scenarios, you can adjust the default properties in [Camera](../../reference/engine/classes/Camera.md) or replace it entirely like for over-the-shoulder, isometric, and weapon scoping views.

## Basic settings

You can configure common camera settings directly within Studio's [StarterPlayer](../../reference/engine/classes/StarterPlayer.md) object. These settings include [zoom distance](#zoom-distance) and various [camera](#camera-mode), [occlusion](#occlusion-mode), and [movement](#movement-mode) modes.

1. In the **Explorer** window, select the **StarterPlayer** object.

   [Upstream media: StarterPlayer in Explorer](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StarterPlayer.png)

1. In the **Properties** window, scroll down to locate the **Camera** section. You can configure the following properties directly or through a script.

   [Upstream media: Camera properties on StarterPlayer in Properties Window](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/StarterPlayer-Camera-Group.png)

### Zoom distance

Together, [CameraMaxZoomDistance](../../reference/engine/classes/StarterPlayer.md) and [CameraMinZoomDistance](../../reference/engine/classes/StarterPlayer.md) set the range in which players can zoom the camera in respect to their player character. Setting a very high maximum such as 500 allows players to zoom the camera far out in space. If you want to lock the camera to a specific distance away from the character and prevent zooming, set both of these properties to the same value.

```lua title="LocalScript - Camera Zoom Range" highlight="5,6"
local Players = game:GetService("Players")

local player = Players.LocalPlayer

player.CameraMaxZoomDistance = 25
player.CameraMinZoomDistance = 50
```

### Camera mode

The [CameraMode](../../reference/engine/classes/StarterPlayer.md) property sets the overall behavior of the camera between two options:

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>**Classic**</td>
    <td>The classic Roblox third-person camera which can be zoomed into first-person. Allows players to zoom in and out (unless zoom is locked) and rotate the camera around their character.</td>
  </tr>
  <tr>
    <td>**LockFirstPerson**</td>
    <td>Locks the camera to first-person mode. When in this mode, all parts/elements of the player's character are invisible to them, except for equipped [Tools](../../reference/engine/classes/Tool.md).</td>
  </tr>
</tbody>
</table>

### Occlusion mode

The [DevCameraOcclusionMode](../../reference/engine/classes/StarterPlayer.md) property controls camera behavior when the player cannot see their character, such as when it's obscured by a [BasePart](../../reference/engine/classes/BasePart.md).

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>**Zoom**</td>
    <td>If the player's character moves behind an object with [Transparency](../../reference/engine/classes/BasePart.md) lower than 0.25, the camera zooms in very close to the character so that it can be seen. Once the character moves back into a viewable position, the camera zooms back out.</td>
  </tr>
  <tr>
    <td>**Invisicam**</td>
    <td>If the player's character moves behind an object with [Transparency](../../reference/engine/classes/BasePart.md) lower than 0.75, the camera remains unmoved but the object becomes semi-transparent so that the character can be seen. Once the character moves back into a viewable position, the object returns to its normal opacity.</td>
  </tr>
</tbody>
</table>



  [Upstream media: Camera occlusion mode: Zoom vs. Invisicam](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/camera/Camera-Occlusion.mp4)

  
**Zoom** and **Invisicam** occlusion modes




### Movement mode

The [DevComputerCameraMovementMode](../../reference/engine/classes/StarterPlayer.md) (computer) and [DevTouchCameraMovementMode](../../reference/engine/classes/StarterPlayer.md) (phone/tablet) determine how the player can move the camera around.

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>**UserChoice**</td>
    <td>The camera will move based on the player's in-game camera settings.</td>
  </tr>
  <tr>
    <td>**Classic**</td>
    <td>The camera remains at its [zoom distance](#zoom-distance), tracking the player's character as it moves around the world. Players can also pitch the camera view up/down and orbit it around their character.</td>
  </tr>
  <tr>
    <td>**Follow**</td>
    <td>Similar to **Classic** but the camera may rotate slightly to face the player's character if they're moving in any direction that isn't parallel to the camera's facing direction.</td>
  </tr>
  <tr>
    <td>**Orbital**</td>
    <td>The camera remains at a fixed zoom distance and tracks the player's character as it moves around the world. Players can orbit the camera around their character but can't pitch the view up or down.</td>
  </tr>
  <tr>
    <td>**CameraToggle**</td>
    <td>Only functional on computers (not phones/tablets) through [DevComputerCameraMovementMode](../../reference/engine/classes/StarterPlayer.md). When the player clicks the right mouse button, the camera toggles between **Classic** mode and a "free&nbsp;look" mode where moving the mouse looks around the world.</td>
  </tr>
</tbody>
</table>

## Script the camera

Each player [client](../../projects/client-server.md) has its own [Camera](../../reference/engine/classes/Camera.md) object residing in the local [Workspace](../../reference/engine/classes/Workspace.md), accessible through the [Workspace.CurrentCamera](../../reference/engine/classes/Workspace.md) property. You can override Roblox's default camera scripts by setting its [CameraType](../../reference/engine/classes/Camera.md) to [Scriptable](../../reference/engine/enums/CameraType.md) and then, most commonly, control the camera through the following properties.

<table>
<thead>
  <tr>
    <th>Property</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[Camera.CFrame](../../reference/engine/classes/Camera.md)</td>
    <td>The [CFrame](../../reference/engine/datatypes/CFrame.md) of the camera. This is the most frequently used property for positioning and orienting a [Scriptable](../../reference/engine/enums/CameraType.md) camera in a game.</td>
  </tr>
  <tr>
    <td>[Camera.FieldOfView](../../reference/engine/classes/Camera.md)</td>
<td>The extent of the observable 3D space that can be seen on screen, measured between 1–120 degrees in the direction defined by [Camera.FieldOfViewMode](../../reference/engine/classes/Camera.md). Default is 70.</td>
  </tr>
	<tr>
    <td>[Camera.CameraType](../../reference/engine/classes/Camera.md)</td>
    <td>Toggles between the various camera behaviors outlined in [CameraType](../../reference/engine/enums/CameraType.md), some of which mimic the selectable [movement modes](#movement-mode). Setting this to [Scriptable](../../reference/engine/enums/CameraType.md) gives you full control of the camera.</td>
  </tr>
	<tr>
    <td>[Camera.Focus](../../reference/engine/classes/Camera.md)</td>
    <td>The point in 3D space where the camera is looking. If you've set [Camera.CameraType](../../reference/engine/classes/Camera.md) to [Scriptable](../../reference/engine/enums/CameraType.md), you should update this property every frame because certain visuals are more detailed depending on how close they are to the focus point.</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/workspace.md) · [Reference home](../../../INDEX.md)
