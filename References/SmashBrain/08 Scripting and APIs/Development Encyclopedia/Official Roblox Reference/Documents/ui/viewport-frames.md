---
title: Viewport frames — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/viewport-frames.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/viewport-frames.md
license: CC-BY-4.0 prose; MIT code samples
---

# Viewport frames

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/viewport-frames.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

A [ViewportFrame](../reference/engine/classes/ViewportFrame.md) uses a camera to render 3D objects into a 2D viewport. Ideal use cases include:

- A minimap of your game directly in the corner of a user's screen.
- 3D models of items in an inventory menu.
- Rotating objects that a character has equipped.

## Viewport configurations

3D objects that users view through a [ViewportFrame](../reference/engine/classes/ViewportFrame.md) can either move with their camera, remain static, or rotate within the [ViewportFrame](../reference/engine/classes/ViewportFrame.md). This object can also include a [Sky](../reference/engine/classes/Sky.md) child as a cubemap for reflections.





### With Camera



If you want a 3D object to move with the camera:

1. Position your camera view within the game so that the object you want to see within the frame is visible.
2. Add a new [ViewportFrame](../reference/engine/classes/ViewportFrame.md) to the [screen](on-screen-containers.md) and then make sure it's selected in the **Explorer**.
3. In the **Properties** window, assign the [CurrentCamera](../reference/engine/classes/ViewportFrame.md) property to the camera:

	 1. Select the [CurrentCamera](../reference/engine/classes/ViewportFrame.md) property. Your cursor changes.
	 2. In the **Explorer** window, click on the top-level [Camera](../reference/engine/classes/Camera.md) object.

4. Parent the desired 3D object to the new [ViewportFrame](../reference/engine/classes/ViewportFrame.md). Note that if you still want to see the object within your game, you must duplicate it in the [Workspace](../reference/engine/classes/Workspace.md) and then parent the **duplicate** object to the [ViewportFrame](../reference/engine/classes/ViewportFrame.md).

When you move your camera, the object will also move within the [ViewportFrame](../reference/engine/classes/ViewportFrame.md).



When you want to update the view of your [ViewportFrame](../reference/engine/classes/ViewportFrame.md), be sure to update the camera, **not** the objects within the view.







### Static



If you want the 3D object to remain static:

1. Position your camera view within the game so that the object you want to see is in the exact position you want to see it within the frame.
2. In the **Explorer** window, duplicate the top-level [Camera](../reference/engine/classes/Camera.md) object, then rename it to an identifiable name like `ViewportCam`.
3. Add a new [ViewportFrame](../reference/engine/classes/ViewportFrame.md) to the [screen](on-screen-containers.md) and then make sure it's selected in the **Explorer**.
4. In the **Properties** window, assign the frame's [CurrentCamera](../reference/engine/classes/ViewportFrame.md) property to the **duplicated** camera:

	 1. Select the [CurrentCamera](../reference/engine/classes/ViewportFrame.md) property. Your cursor changes.
	 2. In the **Explorer** window, click on the duplicated camera object.

5. Parent the desired 3D object to the new [ViewportFrame](../reference/engine/classes/ViewportFrame.md). Note that if you still want to see the object within your game, you must duplicate it in the [Workspace](../reference/engine/classes/Workspace.md) and then parent the **duplicate** object to the [ViewportFrame](../reference/engine/classes/ViewportFrame.md).





### Rotation



If you want a 3D object such as a [BasePart](../reference/engine/classes/BasePart.md) to rotate on its own within the frame:

1. Add a new [ViewportFrame](../reference/engine/classes/ViewportFrame.md) to the [screen](on-screen-containers.md).
2. In the **Explorer** window, drag the desired [BasePart](../reference/engine/classes/BasePart.md) into the new [ViewportFrame](../reference/engine/classes/ViewportFrame.md).
3. Insert a new [LocalScript](../reference/engine/classes/LocalScript.md) into the [ViewportFrame](../reference/engine/classes/ViewportFrame.md) and paste in the following code.

	```lua
	local RunService = game:GetService("RunService")

	local viewportFrame = script.Parent

	-- Parameters to experiment with
	local cameraDistance = 10
	local cameraFieldOfView = 50
	local objectPitchAngle = 40
	local objectRotationSpeed = 50

	-- Viewport camera initialization
	local viewportCamera = Instance.new("Camera")
	viewportCamera.FieldOfView = cameraFieldOfView
	viewportFrame.CurrentCamera = viewportCamera
	viewportCamera.Parent = viewportFrame

	-- Viewport object initialization
	local object = viewportFrame:FindFirstChildWhichIsA("BasePart")
	if object then
		object.CFrame = CFrame.new(0, 0, 0) * CFrame.Angles(math.rad(objectPitchAngle), 0, 0)

		-- Update loop
		local t = 0
		RunService.PostSimulation:Connect(function(delta)
			t += delta
			viewportCamera.CFrame = CFrame.Angles(0, math.rad(t * objectRotationSpeed), 0) * CFrame.new(0, 0, cameraDistance)
		end)
	else
		warn("3D object not found as child of viewport frame")
	end
	```





### Skybox Reflections



[ViewportFrames](../reference/engine/classes/ViewportFrame.md) can use a [Sky](../reference/engine/classes/Sky.md) child as a cubemap for reflections, in which case only the [Sky](../reference/engine/classes/Sky.md) object's six `Skybox[…]` properties are used. Assuming these properties are valid, lighting inside the [ViewportFrame](../reference/engine/classes/ViewportFrame.md) acts similarly to when [Lighting.EnvironmentSpecularScale](../reference/engine/classes/Lighting.md) and [Lighting.EnvironmentDiffuseScale](../reference/engine/classes/Lighting.md) are both set to `1`.

To implement skybox cubemap reflections:

1. Insert a [Sky](../reference/engine/classes/Sky.md) object as a direct child of the [ViewportFrame](../reference/engine/classes/ViewportFrame.md).
1. Set the [Sky](../reference/engine/classes/Sky.md) object's six texture properties ([SkyboxBk](../reference/engine/classes/Sky.md), [SkyboxDn](../reference/engine/classes/Sky.md), [SkyboxFt](../reference/engine/classes/Sky.md), [SkyboxLf](../reference/engine/classes/Sky.md), [SkyboxRt](../reference/engine/classes/Sky.md), [SkyboxUp](https://create.roblox.com/docs/reference/engine/classes/Sky.md%29).
1. For [Parts](../reference/engine/classes/Part.md) that should appear within the frame, set their [Reflectance](../reference/engine/classes/BasePart.md) property greater than 0, or use a reflectant material like [Glass](../reference/engine/enums/Material.md) or [Foil](../reference/engine/enums/Material.md). For [MeshParts](../reference/engine/classes/MeshPart.md) that should appear within the frame, apply a [SurfaceAppearance](../reference/engine/classes/SurfaceAppearance.md) with a properly-configured [MetalnessMap](../reference/engine/classes/SurfaceAppearance.md).






## Lighting and appearance

Lighting within a [ViewportFrame](../reference/engine/classes/ViewportFrame.md) is controlled through three properties:

<table>
  <thead>
    <tr>
      <th>Property</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[Ambient](../reference/engine/classes/ViewportFrame.md)</td>
      <td>Determines the overall lighting hue applied to the area within the viewport frame. Defaults to 
[Color3.fromRGB(200, 200, 200)](../reference/engine/datatypes/Color3.md)
 (ghost grey).</td>
    </tr>
    <tr>
      <td>[LightDirection](../reference/engine/classes/ViewportFrame.md)</td>
      <td>A [Vector3](../reference/engine/datatypes/Vector3.md) representing the direction of the light source from position 
`(0, 0, 0)`
. Defaults to 
`(-1, -1, -1)`
.</td>
    </tr>
    <tr>
      <td>[LightColor](../reference/engine/classes/ViewportFrame.md)</td>
      <td>Color of the directional light. Defaults to 
[Color3.fromRGB(140, 140, 140)](../reference/engine/datatypes/Color3.md)
 (silver).</td>
    </tr>
  </tbody>
</table>

Additionally, you can adjust the overall rendered appearance of the viewport throuugh the following properties:

<table>
  <thead>
    <tr>
      <th>Property</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[ImageColor3](../reference/engine/classes/ViewportFrame.md)</td>
      <td>Changes the image color/tint without modification of the rendered object. The default colorization value is 
[Color3.new(1, 1, 1)](../reference/engine/datatypes/Color3.md)
 (white) at which no color modification occurs.</td>
    </tr>
    <tr>
      <td>[ImageTransparency](../reference/engine/classes/ViewportFrame.md)</td>
      <td>Changes the image transparency without modification of the rendered object. A value of `0` (default) is completely opaque and a value of `1` is completely transparent (invisible).</td>
    </tr>
  </tbody>
</table>

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
