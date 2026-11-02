---
title: UI drag detectors — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/ui-drag-detectors.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/ui-drag-detectors.md
license: CC-BY-4.0 prose; MIT code samples
---

# UI drag detectors

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/ui-drag-detectors.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The [UIDragDetector](../reference/engine/classes/UIDragDetector.md) instance facilitates and encourages interaction with 2D user interface elements in a game, such as sliders, spinners, and more. Key features include:

- Place a [UIDragDetector](../reference/engine/classes/UIDragDetector.md) under any [GuiObject](../reference/engine/classes/GuiObject.md) instance to make it draggable via all user inputs without a single line of code.

- Choose from several [DragStyle](../reference/engine/classes/UIDragDetector.md) options, define how the object responds to motion via [ResponseStyle](../reference/engine/classes/UIDragDetector.md), and optionally apply axis, movement limits, or drag boundaries.

- Scripts can respond to manipulation of dragged objects to drive logic responses, such as adjusting settings.

- [UIDragDetectors](../reference/engine/classes/UIDragDetector.md) work in Studio's edit and play mode as long as you're **not** using the **Select**, **Move**, **Scale**, or **Rotate** tools, nor certain plugins or Studio's **UI** editor tools.

[Upstream media: How to add UI Drag Detectors and Drag in Edit Mode](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-drag-detectors/Showcase.mp4)




For drag detectors that manipulate 3D objects in a game, such as opening doors and drawers or sliding a part around, see [3D Drag Detectors](3D-drag-detectors.md).



## Make UI elements draggable

To make any [GuiObject](../reference/engine/classes/GuiObject.md) instances draggable, simply add a [UIDragDetector](../reference/engine/classes/UIDragDetector.md) as a direct descendant.

1. In the [Explorer](../studio/explorer.md) window, hover over the [GuiObject](../reference/engine/classes/GuiObject.md) instance and click the &CirclePlus; button. A contextual menu displays.
1. From the menu, insert a **UIDragDetector**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StarterGui-UIDragDetector.png)

1. By default, the object will now be draggable in the [LayerCollector](../reference/engine/classes/LayerCollector.md) interface.



Remember that [UIDragDetectors](../reference/engine/classes/UIDragDetector.md) only work in Studio if you're **not** using the **Select**, **Move**, **Scale**, or **Rotate** tools, nor certain plugins or Studio's **UI** editor tools.



## Customize UI drag detectors

### Drag style

[UIDragDetectors](../reference/engine/classes/UIDragDetector.md) map cursor motion to calculate proposed 2D motion and/or rotation. Through the [DragStyle](../reference/engine/classes/UIDragDetector.md) property, you can choose from different mappings to suit your needs. For example, [UIDragDetectorDragStyle.TranslatePlane](../reference/engine/enums/UIDragDetectorDragStyle.md) produces translation in the 2D plane of the [LayerCollector](../reference/engine/classes/LayerCollector.md), while [UIDragDetectorDragStyle.Rotate](../reference/engine/enums/UIDragDetectorDragStyle.md) normally produces a rotation instead of translation.

<table>
<thead>
	<tr>
		<th>Setting</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[TranslateLine](../reference/engine/enums/UIDragDetectorDragStyle.md)</td>
		<td>1D motion along the detector's [DragAxis](../reference/engine/classes/UIDragDetector.md).</td>
	</tr>
	<tr>
		<td>[TranslatePlane](../reference/engine/enums/UIDragDetectorDragStyle.md)</td>
		<td>2D motion in the plane of the [LayerCollector](../reference/engine/classes/LayerCollector.md).</td>
	</tr>
	<tr>
		<td>[Rotate](../reference/engine/enums/UIDragDetectorDragStyle.md)</td>
		<td>By default, rotation about the absolute center position of the detector's parent [GuiObject](../reference/engine/classes/GuiObject.md). If [ReferenceUIInstance](../reference/engine/classes/UIDragDetector.md) is set, rotation happens about that instance's absolute center position.</td>
	</tr>
	<tr>
		<td>[Scriptable](../reference/engine/enums/UIDragDetectorDragStyle.md)</td>
		<td>Calculates desired motion via a custom function provided through [SetDragStyleFunction()](../reference/engine/classes/UIDragDetector.md).</td>
	</tr>
</tbody>
</table>

### Drag direction

By default, 2D motion and the associated [DragStyle](../reference/engine/classes/UIDragDetector.md) map to the space of the ancestor [LayerCollector](../reference/engine/classes/LayerCollector.md). However, you may want to change the [ReferenceUIInstance](../reference/engine/classes/UIDragDetector.md) or the [DragAxis](../reference/engine/classes/UIDragDetector.md) when building different UI components.

<table>
<thead>
	<tr>
		<th>Setting</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[ReferenceUIInstance](../reference/engine/classes/UIDragDetector.md)</td>
		<td>A [GuiObject](../reference/engine/classes/GuiObject.md) instance whose local space and absolute center position is the reference space and origin for the detector. Setting this reference affects properties such as [DragUDim2](../reference/engine/classes/UIDragDetector.md), [DragRotation](../reference/engine/classes/UIDragDetector.md), and the behavior of [DragAxis](../reference/engine/classes/UIDragDetector.md).</td>
		<td>`nil`</td>
	</tr>
	<tr>
		<td>[DragAxis](../reference/engine/classes/UIDragDetector.md)</td>
		<td>[Vector2](../reference/engine/datatypes/Vector2.md) value that defines the axis of movement for the dragged object when [DragStyle](../reference/engine/classes/UIDragDetector.md) is set to [UIDragDetectorDragStyle.TranslateLine](../reference/engine/enums/UIDragDetectorDragStyle.md). The axis is defined in the local space of the [UIDragDetector](../reference/engine/classes/UIDragDetector.md) unless [ReferenceUIInstance](../reference/engine/classes/UIDragDetector.md) is defined, in which case the axis is defined in that instance's local space.</td>
		<td>(1,&nbsp;0)</td>
	</tr>
</tbody>
</table>

### Response to motion

The [UIDragDetector.ResponseStyle](../reference/engine/classes/UIDragDetector.md) property specifies how an object's position value is changed by the proposed motion. The custom response styles let you use the resulting [UIDragDetector.DragUDim2](../reference/engine/classes/UIDragDetector.md) and [UIDragDetector.DragRotation](../reference/engine/classes/UIDragDetector.md) values as desired, without having the detector's parent execute the proposed motion.

<table>
<thead>
	<tr>
		<th>Setting</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[Offset](../reference/engine/enums/UIDragDetectorResponseStyle.md)</td>
		<td>Move by the [Offset](../reference/engine/datatypes/UDim.md) values of the detector's parent's [GuiObject.Position](../reference/engine/classes/GuiObject.md) value. This is the setting by default.</td>
	</tr>
	<tr>
		<td>[Scale](../reference/engine/enums/UIDragDetectorResponseStyle.md)</td>
		<td>Move by the [Scale](../reference/engine/datatypes/UDim.md) values of the detector's parent's [GuiObject.Position](../reference/engine/classes/GuiObject.md) value.</td>
	</tr>
	<tr>
		<td>[CustomOffset](../reference/engine/enums/UIDragDetectorResponseStyle.md)</td>
		<td>The UI element will not move at all, but the [Offset](../reference/engine/datatypes/UDim.md) values of the detector's [DragUDim2](../reference/engine/classes/UIDragDetector.md) will still be updated and the detector's events will still fire, allowing you to respond to drag manipulation however you'd like.</td>
	</tr>
	<tr>
		<td>[CustomScale](../reference/engine/enums/UIDragDetectorResponseStyle.md)</td>
		<td>The UI element will not move at all, but the [Scale](../reference/engine/datatypes/UDim.md) values of the detector's [DragUDim2](../reference/engine/classes/UIDragDetector.md) will still be updated and the detector's events will still fire, allowing you to respond to drag manipulation however you'd like.</td>
	</tr>
</tbody>
</table>

### Translation & rotation limits

By default, there are no limits to 2D motion behind the inherent restrictions of the [DragStyle](../reference/engine/classes/UIDragDetector.md). Limits for both minimum and maximum translations and rotations can be declared with the following properties if desired. Additionally, you can define how the dragged object is constrained within the bounds of a specified [GuiObject](../reference/engine/classes/GuiObject.md) such as a [Frame](../reference/engine/classes/Frame.md).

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
		<td>[MinDragTranslation](../reference/engine/classes/UIDragDetector.md)

		[MaxDragTranslation](../reference/engine/classes/UIDragDetector.md)</td>
		<td>Limits to drag translation in each dimension, defined by a [UDim2](../reference/engine/datatypes/UDim2.md) value. If [MaxDragTranslation](../reference/engine/classes/UIDragDetector.md) is greater than [MinDragTranslation](../reference/engine/classes/UIDragDetector.md), translation will be clamped within that range.</td>
		<td>\{0,&nbsp;0\},&nbsp;\{0,&nbsp;0\}</td>
	</tr>
	<tr>
		<td>[MinDragAngle](../reference/engine/classes/UIDragDetector.md)

		[MaxDragAngle](../reference/engine/classes/UIDragDetector.md)</td>
		<td>Only relevant if [DragStyle](../reference/engine/classes/UIDragDetector.md) is set to [UIDragDetectorDragStyle.Rotate](../reference/engine/enums/UIDragDetectorDragStyle.md), or if the functions set through [SetDragStyleFunction()](../reference/engine/classes/UIDragDetector.md) or [AddConstraintFunction()](../reference/engine/classes/UIDragDetector.md) defines a rotation value. If [MaxDragAngle](../reference/engine/classes/UIDragDetector.md) is greater than [MinDragAngle](../reference/engine/classes/UIDragDetector.md), rotation will be clamped within that range.</td>
		<td>0</td>
	</tr>
	<tr>
		<td>[BoundingBehavior](../reference/engine/classes/UIDragDetector.md)</td>
		<td>Determines the [UIDragDetector](../reference/engine/classes/UIDragDetector.md) instance's bounding behavior when its [BoundingUI](../reference/engine/classes/UIDragDetector.md) is set. Setting this to [EntireObject](../reference/engine/enums/UIDragDetectorBoundingBehavior.md) bounds the entire dragged UI within the [BoundingUI](../reference/engine/classes/UIDragDetector.md), while setting it to [HitPoint](../reference/engine/enums/UIDragDetectorBoundingBehavior.md) bounds the dragged UI only by the exact hit/grab point and its respective position after translation/rotation. As a convenience, the default of [Automatic](../reference/engine/enums/UIDragDetectorBoundingBehavior.md) mimics the [EntireObject](../reference/engine/enums/UIDragDetectorBoundingBehavior.md) behavior for a UI object that's entirely contained by the [BoundingUI](../reference/engine/classes/UIDragDetector.md), or else [HitPoint](../reference/engine/enums/UIDragDetectorBoundingBehavior.md) for a UI object that's partially outside the [BoundingUI](../reference/engine/classes/UIDragDetector.md).</td>
		<td>[Automatic](../reference/engine/enums/UIDragDetectorBoundingBehavior.md)</td>
	</tr>
</tbody>
</table>

### Speed adjustments

Through [SelectionModeDragSpeed](../reference/engine/classes/UIDragDetector.md) and [SelectionModeRotateSpeed](../reference/engine/classes/UIDragDetector.md), you can fine‑tune the maximum drag/rotate speeds for a detector. Furthermore, through [UIDragSpeedAxisMapping](../reference/engine/classes/UIDragDetector.md), you can fine‑tune the **X**/**Y** dimension dragging speeds, based on the detector's [SelectionModeDragSpeed](../reference/engine/classes/UIDragDetector.md).

<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[SelectionModeDragSpeed](../reference/engine/classes/UIDragDetector.md)</td>
		<td>Defines the maximum drag speed for translation as a combination of [Scale](../reference/engine/datatypes/UDim.md) and [Offset](../reference/engine/datatypes/UDim.md) of the first ancestor [ScreenGui](../reference/engine/classes/ScreenGui.md) or [SurfaceGui](../reference/engine/classes/SurfaceGui.md) the [UIDragDetector](../reference/engine/classes/UIDragDetector.md) belongs to.</td>
	</tr>
	<tr>
		<td>[SelectionModeRotateSpeed](../reference/engine/classes/UIDragDetector.md)</td>
		<td>Defines the maximum angle per second at which the [UIDragDetector](../reference/engine/classes/UIDragDetector.md) can rotate.</td>
	</tr>
	<tr>
		<td>[UIDragSpeedAxisMapping](../reference/engine/classes/UIDragDetector.md)</td>
		<td>Determines the **X**/**Y** dimension dragging speeds, based on the detector's [SelectionModeDragSpeed](../reference/engine/classes/UIDragDetector.md). The default is [XY](../reference/engine/enums/UIDragSpeedAxisMapping.md), meaning the **X** and **Y** axis speeds are based off the **X** and **Y** [Scale](https://create.roblox.com/docs/reference/engine/datatypes/UDim.md%29/%5BOffset%5D%28../reference/engine/datatypes/UDim) values respectively.

Alternatives are [XX](../reference/engine/enums/UIDragSpeedAxisMapping.md) and [YY](../reference/engine/enums/UIDragSpeedAxisMapping.md), meaning both the **X** and **Y** axis speeds are based off the **X** ([XX](https://create.roblox.com/docs/reference/engine/enums/UIDragSpeedAxisMapping.md%29) or **Y** ([YY](https://create.roblox.com/docs/reference/engine/enums/UIDragSpeedAxisMapping.md%29) axis for [Scale](../reference/engine/datatypes/UDim.md), while the [Offset](../reference/engine/datatypes/UDim.md) values still apply to their respective axis. For example, if the first ancestor [ScreenGui](../reference/engine/classes/ScreenGui.md) is sized 800&times;600 and [SelectionModeDragSpeed](../reference/engine/classes/UIDragDetector.md) is 
`{0.1, 10}, {0.1, 20}`
, a setting of [XX](../reference/engine/enums/UIDragSpeedAxisMapping.md) results in an **X**/**Y** drag speed of `80+10`/`80+20`, while [YY](../reference/engine/enums/UIDragSpeedAxisMapping.md) results in `60+10`/`60+20` (note the [Offset](../reference/engine/datatypes/UDim.md) values remain the same in both cases).</td>
	</tr>
</tbody>
</table>

## Script responses to clicking and dragging

Through [event signals](#event-signals), property changes, [Scriptable](../reference/engine/enums/UIDragDetectorDragStyle.md) drag style, and custom functions, scripts can respond to the manipulation of dragged UI elements to drive various settings or make logical decisions, such as sliders that adjust music and sound effect volume separately.



For user-initiated script responses like [Event Signals](#event-signals) and [Scripted Drag Style](#scripted-drag-style), you'll most commonly need to put your script code inside a [LocalScript](../reference/engine/classes/LocalScript.md), or a [Script](../reference/engine/classes/Script.md) with [RunContext](../reference/engine/classes/BaseScript.md) set to [Client](../reference/engine/enums/RunContext.md).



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
		<td>[DragStart](../reference/engine/classes/UIDragDetector.md)</td>
		<td>Fires when a user starts dragging the object.</td>
	</tr>
	<tr>
		<td>[DragContinue](../reference/engine/classes/UIDragDetector.md)</td>
		<td>Fires when a user continues dragging the object after [DragStart](../reference/engine/classes/UIDragDetector.md) has been initiated.</td>
	</tr>
	<tr>
		<td>[DragEnd](../reference/engine/classes/UIDragDetector.md)</td>
		<td>Fires when a user stops dragging the object.</td>
	</tr>
</tbody>
</table>

The following slider designates its container as the [BoundingUI](../reference/engine/classes/UIDragDetector.md) to limit its movement within the container area, allowing the scale‑based [TranslateLine](../reference/engine/enums/UIDragDetectorDragStyle.md) drag to be limited to the full width of the container without extra scripting.

[Upstream media: Video demonstrating event signals utilized to implement a transparency slider widget.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-drag-detectors/Transparency-Slider.mp4)




To test this example, download the <a href="../assets/ui/ui-drag-detectors/TransparencySlider.rbxm">`TransparencySlider.rbxm`</a> file, right‑click [StarterGui](../reference/engine/classes/StarterGui.md) in the [Explorer](../studio/explorer.md) window, select **Insert**&nbsp;⟩ **Import&nbsp;Roblox&nbsp;Model**, and choose the downloaded file.



```lua title="UIDragDetector - Event Signal Transparency Change"
-- Hierarchy is SliderContainer ⟩ Handle ⟩ UIDragDetector ⟩ (this script)
local sliderContainer = script.Parent.Parent.Parent
local handle = sliderContainer:FindFirstChild("Handle")
local uiDragDetector = handle:FindFirstChildWhichIsA("UIDragDetector")

uiDragDetector.ResponseStyle = Enum.UIDragDetectorResponseStyle.Scale  -- Set dragging by scale
uiDragDetector.DragStyle = Enum.UIDragDetectorDragStyle.TranslateLine  -- Restricts dragging to line
uiDragDetector.BoundingUI = sliderContainer

-- Initially set container transparency to X scale value of handle
sliderContainer.BackgroundTransparency = 1 - handle.Position.X.Scale

-- Expand handle border to indicate grab start
uiDragDetector.DragStart:Connect(function(inputPosition)
	handle:FindFirstChildWhichIsA("UIStroke").Thickness = 6
end)

-- Change transparency by how much it dragged in scale
uiDragDetector.DragContinue:Connect(function(inputPosition)
	sliderContainer.BackgroundTransparency = 1 - handle.Position.X.Scale
end)

-- Revert handle border to indicate grab end
uiDragDetector.DragEnd:Connect(function(inputPosition)
	handle:FindFirstChildWhichIsA("UIStroke").Thickness = 4
end)
```

### Position & rotation changes

In addition to [event signals](#event-signals), you can monitor changes to the detector's [DragUDim2](../reference/engine/classes/UIDragDetector.md) and/or [DragRotation](../reference/engine/classes/UIDragDetector.md) properties directly.

The following detector has its [DragStyle](../reference/engine/classes/UIDragDetector.md) set to [Rotate](../reference/engine/enums/UIDragDetectorDragStyle.md), allowing users to drag the handle around the hue rotator ring, all while detecting changes to drag rotation through [Instance:GetPropertyChangedSignal()](../reference/engine/classes/Instance.md).

[Upstream media: Video demonstrating property change detection to implement a hue rotator widget.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-drag-detectors/Hue-Rotator.mp4)




To test this example, download the <a href="../assets/ui/ui-drag-detectors/HueRotator.rbxm">`HueRotator.rbxm`</a> file, right‑click [StarterGui](../reference/engine/classes/StarterGui.md) in the [Explorer](../studio/explorer.md) window, select **Insert**&nbsp;⟩ **Import&nbsp;Roblox&nbsp;Model**, and choose the downloaded file.



```lua title="UIDragDetector - DragRotation Change"
local handle = script.Parent.Parent  -- UI element to drag
local uiDragDetector = handle:FindFirstChildWhichIsA("UIDragDetector")

uiDragDetector.DragStyle = Enum.UIDragDetectorDragStyle.Rotate  -- Set drag style to rotate

local function changeHue()
	local currAngle = (math.fmod(handle.Rotation, 360)) / 360
	if currAngle < 0 then
		currAngle += 1
	end
	handle.BackgroundColor3 = Color3.fromHSV(currAngle, 1, 1)
end

-- Initially set hue to handle rotation
changeHue()

-- Connect function to GetPropertyChangedSignal() of the detector's drag rotation
uiDragDetector:GetPropertyChangedSignal("DragRotation"):Connect(changeHue)
```

### Scripted drag style

If you set a detector's [UIDragDetector.DragStyle](../reference/engine/classes/UIDragDetector.md) to [UIDragDetectorDragStyle.Scriptable](../reference/engine/enums/UIDragDetectorDragStyle.md), you can provide your own function that takes in a [Vector2](../reference/engine/datatypes/Vector2.md) of the input position and returns a [UDim2](../reference/engine/datatypes/UDim2.md) (position) and a float (rotation). The detector will update the object to the computed position/rotation based off of the returns, the [DragSpace](../reference/engine/classes/UIDragDetector.md) property, and the [DragRelativity](../reference/engine/classes/UIDragDetector.md) property.

By default, the returned [UDim2](../reference/engine/datatypes/UDim2.md) and float will be the **final** desired position/rotation in the local space of the detector's parent. Existing translation/rotation limits will still apply, as will boundary limits imposed by a specified [BoundingUI](../reference/engine/classes/UIDragDetector.md) instance.

The following example drags a UI element following a sine wave computed by the change in **X** coordinate input. Note that the detector's [DragSpace](../reference/engine/classes/UIDragDetector.md) is set to [UIDragDetectorDragSpace.Relative](../reference/engine/enums/UIDragDetectorDragSpace.md).

```lua title="UIDragDetector - Drag Following Sine Wave"
local frame = script.Parent  -- UI element to drag
local uiDragDetector = frame:FindFirstChildWhichIsA("UIDragDetector")

local initialXValue = 0
local maxHeightChange = 200
local pixelsPerRadian = 75  -- Lower this value to increase frequency

uiDragDetector.DragStart:Connect(function(inputPosition)
	initialXValue = inputPosition.X
end)

local function computeSinWaveCoordinate(inputPosition)
	local deltaX = inputPosition.X - initialXValue
	-- Negative Y delta so that it goes "up" on the screen with positive Y change
	local deltaY = -math.sin(deltaX / pixelsPerRadian) * maxHeightChange
	return UDim2.fromOffset(deltaX, deltaY)
end

uiDragDetector:SetDragStyleFunction(computeSinWaveCoordinate)
```

### Custom constraint function

[UIDragDetectors](../reference/engine/classes/UIDragDetector.md) do not have built-in motion rules about grids and snapping, but you can register custom constraint functions to edit the detector's [UIDragDetector.DragUDim2](../reference/engine/classes/UIDragDetector.md) and [UIDragDetector.DragRotation](../reference/engine/classes/UIDragDetector.md) before they are applied. For example, you can keep motion on a grid by rounding positions to specific increments, or define allowed areas of motion. Note that this is applied **before** any existing translation/rotation limits.



Multiple constraint functions can be registered and they will be called in the order of their priority value passed in upon registration, from least to greatest.



The following example utilizes a constraint function that clamps the planar drag into an **X**/**Y** grid based on the number of rows and columns. Note that the detector's [ResponseStyle](../reference/engine/classes/UIDragDetector.md) is set to [UIDragDetectorResponseStyle.Scale](../reference/engine/enums/UIDragDetectorResponseStyle.md) and its [BoundingUI](../reference/engine/classes/UIDragDetector.md) is set to the grid container.

[Upstream media: Video demonstrating a custom constraint function that clamps the planar drag into a grid.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-drag-detectors/Grid-Drag.mp4)




To test this example, download the <a href="../assets/ui/ui-drag-detectors/GridDrag.rbxm">`GridDrag.rbxm`</a> file, right‑click [StarterGui](../reference/engine/classes/StarterGui.md) in the [Explorer](../studio/explorer.md) window, select **Insert**&nbsp;⟩ **Import&nbsp;Roblox&nbsp;Model**, and choose the downloaded file.



```lua title="UIDragDetector - Drag in Grid, Snapping to Tiles"
-- Hierarchy is GridContainer ⟩ Handle ⟩ UIDragDetector ⟩ (this script)
local gridContainer = script.Parent.Parent.Parent
local handle = gridContainer:FindFirstChild("Handle")  -- UI element to drag
local uiDragDetector = handle:FindFirstChildWhichIsA("UIDragDetector")

uiDragDetector.ResponseStyle = Enum.UIDragDetectorResponseStyle.Scale  -- Set dragging by scale
uiDragDetector.DragRelativity = Enum.UIDragDetectorDragRelativity.Relative
uiDragDetector.BoundingUI = gridContainer

local NUM_COLUMNS = 10
local NUM_ROWS = 5

local xScaleIncrement = 1 / NUM_COLUMNS
local yScaleIncrement = 1 / NUM_ROWS
local initialParentPosition = uiDragDetector.Parent.Position

uiDragDetector.DragStart:Connect(function()
	initialParentPosition = uiDragDetector.Parent.Position
end)

local function dragToGridOnly(proposedPosition, proposedRotation)
	local griddedXScale = math.round(proposedPosition.X.Scale / xScaleIncrement) * xScaleIncrement
	local griddedYScale = math.round(proposedPosition.Y.Scale / yScaleIncrement) * yScaleIncrement

	return UDim2.fromScale(griddedXScale, griddedYScale), proposedRotation
end

uiDragDetector:AddConstraintFunction(1, dragToGridOnly)
```

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
