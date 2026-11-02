---
title: 3D drag detectors — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/3D-drag-detectors.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/3D-drag-detectors.md
license: CC-BY-4.0 prose; MIT code samples
---

# 3D drag detectors

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/3D-drag-detectors.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The [DragDetector](../reference/engine/classes/DragDetector.md) instance facilitates and encourages interaction with 3D objects in a game, such as opening doors and drawers, sliding a part around, grabbing and tossing a bowling ball, pulling back and firing a slingshot, and much more. Key features include:

- Place a [DragDetector](../reference/engine/classes/DragDetector.md) under any [BasePart](../reference/engine/classes/BasePart.md) or [Model](../reference/engine/classes/Model.md) to [make it draggable](#make-objects-draggable) via all inputs (mouse, touch, gamepad, and VR), all without a single line of code.

- Choose from several [drag styles](#drag-style), define how the object [responds to motion](#response-to-motion), and optionally apply [axis or movement limits](#axis--movement-limits).

- Scripts can [respond to manipulation of dragged objects](#script-responses-to-clicking-and-dragging) to drive UI or make logical decisions, such as adjusting the light level in a room based on a sliding wall switch dimmer.

- Players can manipulate anchored parts or models and they'll stay exactly where you put them upon release.

- [DragDetectors](../reference/engine/classes/DragDetector.md) work in Studio as long as you're **not** using the **Select**, **Move**, **Scale**, or **Rotate** tools, making it easier to test and adjust draggable objects while editing.

[Upstream media: Drag detectors used in a variety of implementations in the 3D world](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/3D-drag-detectors/Showcase.mp4)


## Make objects draggable

To make any part or model draggable, simply add a [DragDetector](../reference/engine/classes/DragDetector.md) as a direct descendant.

1. In the [Explorer](../studio/explorer.md) window, hover over the [Part](../reference/engine/classes/Part.md), [MeshPart](../reference/engine/classes/MeshPart.md), or [Model](../reference/engine/classes/Model.md) and click the &CirclePlus; button. A contextual menu displays.
1. From the menu, insert a **DragDetector**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Model-DragDetector.png)

1. By default, the object will now be draggable in the ground plane, but you can customize its [DragStyle](../reference/engine/classes/DragDetector.md), define how it [responds to motion](#response-to-motion), and optionally apply [axis or movement limits](#axis--movement-limits).



Remember that [DragDetectors](../reference/engine/classes/DragDetector.md) only work in Studio if you're **not** using the **Select**, **Move**, **Scale**, or **Rotate** tools.



## Customize drag detectors

### Drag style

[DragDetectors](../reference/engine/classes/DragDetector.md) map cursor motion to virtual lines and planes to calculate proposed 3D motion. Through the [DragStyle](../reference/engine/classes/DragDetector.md) property, you can choose from different mappings to suit your needs. For example, **TranslatePlane** produces translation in a virtual plane, whereas **RotateAxis** produces rotation about a virtual axis.

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[TranslateLine](../reference/engine/enums/DragDetectorDragStyle.md)</td>
    <td>1D motion along the detector's [Axis](../reference/engine/classes/DragDetector.md), by default the world **Y** axis.</td>
  </tr>
  <tr>
    <td>[TranslatePlane](../reference/engine/enums/DragDetectorDragStyle.md)</td>
    <td>2D motion in the plane perpendicular to the detector's [Axis](../reference/engine/classes/DragDetector.md), by default the world **XZ** plane.</td>
  </tr>
	<tr>
    <td>[TranslatePlaneOrLine](../reference/engine/enums/DragDetectorDragStyle.md)</td>
    <td>2D motion in the plane perpendicular to the detector's [Axis](../reference/engine/classes/DragDetector.md) and, when the [modifier](#modifier-input) is active, 1D motion along the detector's [Axis](../reference/engine/classes/DragDetector.md).</td>
  </tr>
	<tr>
    <td>[TranslateLineOrPlane](../reference/engine/enums/DragDetectorDragStyle.md)</td>
    <td>1D motion along the detector's [Axis](../reference/engine/classes/DragDetector.md) and, when the [modifier](#modifier-input) is active, 2D motion in the plane perpendicular to the detector's [Axis](../reference/engine/classes/DragDetector.md).</td>
  </tr>
	<tr>
    <td>[TranslateViewPlane](../reference/engine/enums/DragDetectorDragStyle.md)</td>
    <td>2D motion in the plane perpendicular to the camera's view. In this mode, the plane is constantly updated, even while dragging, and will always face the camera's current view.</td>
  </tr>
	<tr>
    <td>[RotateAxis](../reference/engine/enums/DragDetectorDragStyle.md)</td>
    <td>Rotation about the detector's [Axis](../reference/engine/classes/DragDetector.md), by default the world **Y** axis.</td>
  </tr>
	<tr>
    <td>[RotateTrackball](../reference/engine/enums/DragDetectorDragStyle.md)</td>
    <td>Trackball rotation, further customized through the [TrackballRadialPullFactor](../reference/engine/classes/DragDetector.md) and [TrackballRollFactor](../reference/engine/classes/DragDetector.md) properties.</td>
  </tr>
	<tr>
    <td>[BestForDevice](../reference/engine/enums/DragDetectorDragStyle.md)</td>
    <td>**TranslatePlaneOrLine** for mouse and gamepad; **TranslatePlane** for touch; **6DOF** for VR.</td>
  </tr>
	<tr>
    <td>[Scriptable](../reference/engine/enums/DragDetectorDragStyle.md)</td>
    <td>Calculates desired motion via a custom function provided through [SetDragStyleFunction()](../reference/engine/classes/DragDetector.md).</td>
  </tr>
</tbody>
</table>

### Drag direction

By default, 3D motion and the associated [DragStyle](../reference/engine/classes/DragDetector.md) map to world space. However, you may want to change the [ReferenceInstance](../reference/engine/classes/DragDetector.md), [Orientation](../reference/engine/classes/DragDetector.md), or [Axis](../reference/engine/classes/DragDetector.md), for example when building drag detectors into [models with adjustable parts](#anchored-models-with-adjustable-parts).

<table>
<thead>
  <tr>
    <th>Property</th>
    <th>Description</th>
		<th>Default</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[ReferenceInstance](../reference/engine/classes/DragDetector.md)</td>
    <td>An instance whose pivot provides the **reference frame** for the drag detector. The [DragFrame](../reference/engine/classes/DragDetector.md) is expressed relative to this reference frame which may be retrieved via [GetReferenceFrame()](../reference/engine/classes/DragDetector.md). If the reference frame is `nil`, translation will be in the direction of (or in the plane perpendicular to) the [Axis](../reference/engine/classes/DragDetector.md) property in world space.</td>
		<td>`nil`</td>
  </tr>
  <tr>
    <td>[Orientation](../reference/engine/classes/DragDetector.md)</td>
    <td>Specifies the **YXZ** rotation of axes of motion relative to the reference frame (does not change the orientation of the reference frame itself). Linear translation and axial rotation will be on this reoriented **Y** axis, and planar translation in the **XZ** plane. Changing this value automatically updates [Axis](../reference/engine/classes/DragDetector.md) and vice versa.</td>
		<td>(0,&nbsp;0,&nbsp;0)</td>
  </tr>
	<tr>
    <td>[Axis](../reference/engine/classes/DragDetector.md)</td>
    <td>The primary axis of motion, expressed relative to the reference frame. Changing this value automatically updates [Orientation](../reference/engine/classes/DragDetector.md) and vice versa.</td>
		<td>(0,&nbsp;1,&nbsp;0)</td>
  </tr>
</tbody>
</table>

### Response to motion

The [ResponseStyle](../reference/engine/classes/DragDetector.md) property specifies how an object responds to the proposed motion, depending on whether the object is [Anchored](../reference/engine/classes/BasePart.md) or not.

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Anchored behavior</th>
		<th>Unanchored behavior</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[Geometric](../reference/engine/enums/DragDetectorResponseStyle.md)</td>
    <td>Both inside the running game and in Studio edit mode, the position/orientation of an anchored object will be updated to exactly reflect the proposed motion.</td>
		<td>For an unanchored object, behavior is the same as for an anchored object. However, in a running game, the object will be anchored at the start of the drag and restored to unanchored upon drag release.</td>
  </tr>
  <tr>
    <td>[Physical](../reference/engine/enums/DragDetectorResponseStyle.md)</td>
    <td>An anchored object will default to **Geometric** behavior, as it is not affected by forces.</td>
		<td>An unanchored object will be moved by [constraint forces](#physics-response) that attempt to bring it to the desired position and/or orientation given by the proposed motion. </td>
  </tr>
	<tr>
    <td>[Custom](../reference/engine/enums/DragDetectorResponseStyle.md)</td>
    <td>The object will not move at all, but [DragFrame](../reference/engine/classes/DragDetector.md) will still be updated and you can [respond to drag manipulation](#script-responses-to-clicking-and-dragging) however you'd like.</td>
		<td>(same as anchored)</td>
  </tr>
</tbody>
</table>



Remember that [DragDetectors](../reference/engine/classes/DragDetector.md) only work in Studio if you're **not** using the **Select**, **Move**, **Scale**, or **Rotate** tools.



### Axis & movement limits

By default, there are no limits to 3D motion beyond the inherent restrictions of the [DragStyle](../reference/engine/classes/DragDetector.md). If necessary, you can apply minimum and maximum limits to both translation and rotation. Note, however, that these are **not** constraints; they merely impede the drag detector's attempts to generate motion in order to remain within limits.

<table>
<thead>
  <tr>
    <th>Properties</th>
    <th>Description</th>
		<th>Default</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[MinDragTranslation](../reference/engine/classes/DragDetector.md)

		[MaxDragTranslation](../reference/engine/classes/DragDetector.md)</td>
    <td>Limits to drag translation in each dimension. If MaxDragTranslation is greater than MinDragTranslation, translation will be clamped within that range.</td>
		<td>(0,&nbsp;0,&nbsp;0)</td>
  </tr>
  <tr>
    <td>[MinDragAngle](../reference/engine/classes/DragDetector.md)

		[MaxDragAngle](../reference/engine/classes/DragDetector.md)</td>
    <td>Only relevant if [DragStyle](../reference/engine/classes/DragDetector.md) is set to **RotateAxis**. If [MaxDragAngle](../reference/engine/classes/DragDetector.md) is greater than [MinDragAngle](../reference/engine/classes/DragDetector.md), rotation will be clamped within that range.</td>
		<td>0</td>
  </tr>
</tbody>
</table>



When using axis/movement limits, you should always set the detector's [ReferenceInstance](../reference/engine/classes/DragDetector.md) so that the limits are relative to a dedicated reference frame. If you fail to establish the reference frame, each drag of the object will reset its limits to its own current world space position/orientation.



### Drag permissions

Permission of players to interact with a given drag detector instance can be specified by the [PermissionPolicy](../reference/engine/classes/DragDetector.md) property. This is set to [DragDetectorPermissionPolicy.Everybody](../reference/engine/enums/DragDetectorPermissionPolicy.md) by default, and it can also be changed to support scripted permission controls as shown in the code sample.

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[Nobody](../reference/engine/enums/DragDetectorPermissionPolicy.md)</td>
    <td>No players can interact with the [DragDetector](../reference/engine/classes/DragDetector.md).</td>
  </tr>
  <tr>
    <td>[Everybody](../reference/engine/enums/DragDetectorPermissionPolicy.md)</td>
    <td>All players can interact with the [DragDetector](../reference/engine/classes/DragDetector.md).</td>
  </tr>
  <tr>
    <td>[Scriptable](../reference/engine/enums/DragDetectorPermissionPolicy.md)</td>
    <td>Players' drag permissions will be determined by a function registered through [SetPermissionPolicyFunction()](../reference/engine/classes/DragDetector.md). Under this setting, failure to register a function or returning an invalid result will prevent all players from dragging.</td>
  </tr>
</tbody>
</table>

```lua title="DragDetector - Scripted Drag Permission"
local dragDetector = script.Parent.DragDetector
dragDetector.PermissionPolicy = Enum.DragDetectorPermissionPolicy.Scriptable

dragDetector:SetPermissionPolicyFunction(function(player, part)
	if player and player:GetAttribute("IsInTurn") then
		return true
	elseif part and not part:GetAttribute("IsDraggable") then
		return false
	else
		return true
	end
end)
```

### Physics response

Assuming a dragger's [response style](#response-to-motion) is set to **Physical** and it is applied to an unanchored object, that object will be moved by constraint forces that attempt to bring it to the position/orientation given by the proposed motion. You can further customize the physical response through the following properties:

<table>
<thead>
  <tr>
    <th>Property</th>
    <th>Description</th>
		<th>Default</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[ApplyAtCenterOfMass](../reference/engine/classes/DragDetector.md)</td>
    <td>When false, drag force is applied at the point the user clicks on. When true, force is applied at the object's center of mass.</td>
		<td>false</td>
  </tr>
  <tr>
    <td>[MaxForce](../reference/engine/classes/DragDetector.md)</td>
    <td>Maximum force applied for the object to reach its goal.</td>
		<td>10000000</td>
  </tr>
	<tr>
    <td>[MaxTorque](../reference/engine/classes/DragDetector.md)</td>
    <td>Maximum torque applied for the object to reach its goal.</td>
		<td>10000</td>
  </tr>
	<tr>
    <td>[Responsiveness](../reference/engine/classes/DragDetector.md)</td>
    <td>Higher values cause the object to reach its goal more rapidly.</td>
		<td>10</td>
  </tr>
</tbody>
</table>

### Modifier input

Some [DragStyle](../reference/engine/classes/DragDetector.md) modes allow users to hold down a **modifier** key/button to manipulate the dragged object in different ways. By default, the modifier is [LeftControl](../reference/engine/enums/KeyCode.md) on PC, [ButtonR1](../reference/engine/enums/KeyCode.md) on gamepad, or [ButtonL2](../reference/engine/enums/KeyCode.md) on VR. You can customize these modifiers through the [KeyboardModeSwitchKeyCode](../reference/engine/classes/DragDetector.md), [GamepadModeSwitchKeyCode](../reference/engine/classes/DragDetector.md), or [VRSwitchKeyCode](../reference/engine/classes/DragDetector.md) properties of the drag detector instance.

### Replication

When the [RunLocally](../reference/engine/classes/DragDetector.md) property is false (default), the client interprets all input to produce data that it sends to the server to perform the drag. In this mode, all custom event signals and registered functions must be in server [Scripts](../reference/engine/classes/Script.md).

When the [RunLocally](../reference/engine/classes/DragDetector.md) property is true, no events are replicated to the server. All custom event signals and registered functions must be in client scripts, and you must use [remote events](../scripting/events/remote.md) to propagate necessary changes to the server.

## Script responses to clicking and dragging

Through [event signals](#event-signals), property changes, [Scriptable](../reference/engine/enums/DragDetectorDragStyle.md) drag style, and custom functions, scripts can respond to the manipulation of dragged objects to drive UI or make logical decisions, such as adjusting the light level in a room based on a sliding wall switch dimmer.

### Event signals

Through the following event signals, you can detect when a user starts, continues, and ends dragging an object.

<table>
<thead>
  <tr>
    <th>Event</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[DragStart](../reference/engine/classes/DragDetector.md)</td>
    <td>Fires when a user starts dragging the object.</td>
  </tr>
  <tr>
    <td>[DragContinue](../reference/engine/classes/DragDetector.md)</td>
    <td>Fires when a user continues dragging the object after [DragStart](../reference/engine/classes/DragDetector.md) has been initiated.</td>
  </tr>
	<tr>
    <td>[DragEnd](../reference/engine/classes/DragDetector.md)</td>
    <td>Fires when a user stops dragging the object.</td>
  </tr>
</tbody>
</table>

```lua title="DragDetector - Event Signals" highlight="7,9,11,13,15,17"
local dragDetector = script.Parent.DragDetector

local highlight = Instance.new("Highlight")
highlight.Enabled = false
highlight.Parent = script.Parent

dragDetector.DragStart:Connect(function()
	highlight.Enabled = true
end)

dragDetector.DragContinue:Connect(function()

end)

dragDetector.DragEnd:Connect(function()
	highlight.Enabled = false
end)
```

### Drag frame changes

In addition to [event signals](#event-signals), you can monitor changes to the detector's [DragFrame](../reference/engine/classes/DragDetector.md) directly.

```lua title="DragDetector - DragFrame Changes" highlight="3,6"
local dragDetector = script.Parent.DragDetector

dragDetector:GetPropertyChangedSignal("DragFrame"):Connect(function()
	local currentDragTranslation = dragDetector.DragFrame.Position
	print(currentDragTranslation)
end)
```

### Scripted drag style

If you set a detector's [DragStyle](../reference/engine/classes/DragDetector.md) to **Scriptable**, you can provide your own function that takes in a [Ray](../reference/engine/datatypes/Ray.md) and returns a world space [CFrame](../reference/engine/datatypes/CFrame.md). The detector will move the motion so that the dragged object goes to that custom location/orientation.

```lua title="DragDetector - Scripted DragStyle" highlight="2,7,31,32,34"
local Workspace = game:GetService("Workspace")

local dragDetector = script.Parent.DragDetector
dragDetector.DragStyle = Enum.DragDetectorDragStyle.Scriptable

local cachedHitPoint = Vector3.zero
local cachedHitNormal = Vector3.yAxis

local function followTheCursor(cursorRay)
	-- Exclude dragged object from raycast detection
	local raycastParams = RaycastParams.new()
	raycastParams.FilterDescendantsInstances = {dragDetector.Parent}
	raycastParams.FilterType = Enum.RaycastFilterType.Exclude

	local hitPoint = Vector3.zero
	local hitNormal = Vector3.yAxis

	local raycastResult = Workspace:Raycast(cursorRay.Origin, cursorRay.Direction, raycastParams)
	if raycastResult then
		hitPoint = raycastResult.Position
		hitNormal = raycastResult.Normal.Unit
	else
		hitPoint = cachedHitPoint
		hitNormal = cachedHitNormal
	end

	cachedHitPoint = hitPoint
	cachedHitNormal = hitNormal

	local lookDir1 = hitNormal:Cross(Vector3.xAxis)
	local lookDir2 = hitNormal:Cross(Vector3.yAxis)
	local lookDir = if lookDir1.Magnitude > lookDir2.Magnitude then lookDir1.Unit else lookDir2.Unit
	return CFrame.lookAt(hitPoint, hitPoint + lookDir, hitNormal)
end

dragDetector:SetDragStyleFunction(followTheCursor)
```

### Custom constraint function

Drag detectors do not have built-in motion rules about grids and snapping, but you can register custom constraint functions to edit the detector's [DragFrame](../reference/engine/classes/DragDetector.md) before it is applied. For example, you can keep motion on a grid by rounding positions to multiples of the grid increment, or simulate a chess game with rules of motion legal to each piece.

```lua title="DragDetector - Custom Constraint Function" highlight="4,14,27,28,30"
local dragDetector = script.Parent.DragDetector
local startPartPosition = nil

local SNAP_INCREMENT = 4

dragDetector.DragStart:Connect(function()
	startPartPosition = script.Parent.Position
end)

dragDetector.DragEnd:Connect(function()
	startPartPosition = nil
end)

local function snapToWorldGrid(proposedMotion)
	if startPartPosition == nil then
		return proposedMotion
	end
	local snapIncrement = SNAP_INCREMENT // 1
	if snapIncrement < 1 then
		return proposedMotion
	end
	local newWorldPosition = startPartPosition + proposedMotion.Position
	local roundedX = ((newWorldPosition.X / snapIncrement + 0.5) // 1) * snapIncrement
	local roundedY = ((newWorldPosition.Y / snapIncrement + 0.5) // 1) * snapIncrement
	local roundedZ = ((newWorldPosition.Z / snapIncrement + 0.5) // 1) * snapIncrement
	local newRoundedWorldPosition = Vector3.new(roundedX, roundedY, roundedZ)
	return proposedMotion.Rotation + (newRoundedWorldPosition - startPartPosition)
end

local connection = dragDetector:AddConstraintFunction(2, snapToWorldGrid)
-- When applicable, remove the constraint function by invoking connection:Disconnect()
```

## Example usage

### Unanchored physical objects

A basic implementation of drag detectors is a tower balance game where players must carefully remove pieces and attempt to keep the tower upright. In the following tower structure, each piece has a child [DragDetector](../reference/engine/classes/DragDetector.md) with a default [DragStyle](../reference/engine/classes/DragDetector.md) of **TranslatePlane** so that players can pull the pieces outward but not upward or downward.

[Upstream media: Drag detectors placed on each piece of a tower balance game](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/3D-drag-detectors/Balance-Tower.mp4)


### Anchored models with adjustable parts

You can easily create and share models which are primarily anchored, but which have one or more child parts/models that players can drag. For example, the following desk has two drawers which players can open to inspect what's inside.

[Upstream media: Drag detectors placed on the drawers of a desk to allow for opening/sliding](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/3D-drag-detectors/Desk-Drawers.mp4)




When making children of models draggable, you should set the drag detector's [ReferenceInstance](../reference/engine/classes/DragDetector.md) to an object within the model that can serve as a dedicated reference frame, for example the desk's top surface. This establishes a consistent reference [CFrame](../reference/engine/datatypes/CFrame.md) for the style/direction of dragging, even if the model is rotated.



### Drag detectors and constraints

You can combine drag detectors with [Constraints](../reference/engine/classes/Constraint.md), for example a marionette puppet. In the following setup, the control handles are anchored, the body parts are unanchored, and constraints hold the marionette together. Moving the handles with the **TranslateViewPlane** [DragStyle](../reference/engine/classes/DragDetector.md) makes the marionette dance, and the individual body parts may also be moved with drag detectors, all while the model retains its integrity.

[Upstream media: Drag detectors placed on the handles of a marionette puppet](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/3D-drag-detectors/Marionette.mp4)


### 3D user interfaces

3D user interfaces are easily achievable through drag detectors, such as adjusting the brightness of a [SpotLight](../reference/engine/classes/SpotLight.md) based on a sliding switch dimmer. You can also detect the **X** and **Z** axes individually to control two different aspects of a 3D user interface, such as the [Size](../reference/engine/classes/ParticleEmitter.md), [Speed](../reference/engine/classes/ParticleEmitter.md), and [Color](../reference/engine/classes/ParticleEmitter.md) of a [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md).

[Upstream media: Drag detectors used in 3D user interface to control a particle emitter](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/3D-drag-detectors/Color-Slider.mp4)


```lua title="DragDetector - 3D User Interface"
local model = script.Parent
local slider = model.SliderPart
local originPart = model.OriginPart
local emitter = script.Parent.EmitterPart.ParticleEmitter

local dragDetector = slider.DragDetector
dragDetector.ReferenceInstance = originPart
dragDetector.MinDragTranslation = Vector3.zero
dragDetector.MaxDragTranslation = Vector3.new(10, 0, 10)

local dragRangeX = dragDetector.MaxDragTranslation.X - dragDetector.MinDragTranslation.X
local dragRangeZ = dragDetector.MaxDragTranslation.Z - dragDetector.MinDragTranslation.Z

local MIN_PARTICLE_SIZE = 1
local MAX_PARTICLE_SIZE = 1.5
local MIN_PARTICLE_SPEED = 2.5
local MAX_PARTICLE_SPEED = 5
local COLOR1 = Color3.fromRGB(255, 150, 0)
local COLOR2 = Color3.fromRGB(255, 0, 50)

local function updateParticles(emitter)
	local dragFactorX = (dragDetector.DragFrame.Position.X - dragDetector.MinDragTranslation.X) / dragRangeX
	local dragFactorZ = (dragDetector.DragFrame.Position.Z - dragDetector.MinDragTranslation.Z) / dragRangeZ

	-- Adjust particle size and speed based on drag detector X factor
	emitter.Size = NumberSequence.new{
		NumberSequenceKeypoint.new(0, 0),
		NumberSequenceKeypoint.new(0.1, MIN_PARTICLE_SIZE + ((MAX_PARTICLE_SIZE - MIN_PARTICLE_SIZE) * dragFactorX)),
		NumberSequenceKeypoint.new(1, 0)
	}
	local speed = MIN_PARTICLE_SPEED + ((MAX_PARTICLE_SPEED - MIN_PARTICLE_SPEED) * dragFactorX)
	emitter.Speed = NumberRange.new(speed, speed * 1.2)
	-- Adjust particle color based on drag detector Z factor
	local color = COLOR2:Lerp(COLOR1, dragFactorZ)
	emitter.Color = ColorSequence.new{
		ColorSequenceKeypoint.new(0, color),
		ColorSequenceKeypoint.new(1, color)
	}
end

dragDetector:GetPropertyChangedSignal("DragFrame"):Connect(function()
	updateParticles(emitter)
end)
```

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
