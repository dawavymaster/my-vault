---
title: 2D paths — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/2D-paths.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/2D-paths.md
license: CC-BY-4.0 prose; MIT code samples
---

# 2D paths

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/2D-paths.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The [Path2D](../reference/engine/classes/Path2D.md) instance, along with its API methods and properties, lets you implement 2D splines and 2D curved lines, useful for UI effects like path‑based animations and graph editors.

[Upstream media: Video showing a UI object animating back and forth across a complex path.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path2D.mp4)


## Create a 2D path

To add a [Path2D](../reference/engine/classes/Path2D.md) to the screen or an in-game object:

1. In the [Explorer](../studio/explorer.md) window, insert a [Path2D](../reference/engine/classes/Path2D.md) instance under a visible [ScreenGui](../reference/engine/classes/ScreenGui.md) or [SurfaceGui](../reference/engine/classes/SurfaceGui.md) (it does not need to be a direct child).

   [Upstream media: Path2D instance parented to a ScreenGui in the Explorer hierarchy.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StarterGui-ScreenGui-Path2D.png)

2. Select the new [Path2D](../reference/engine/classes/Path2D.md) to reveal the in-viewport tooling widget. By default, the **Add&nbsp;Point** tool is selected.

   [Upstream media: Add Point tool indicated in the 2D path editor widget.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Widget-Add-Point.png)

3. Begin clicking on the screen to add a series of **control points** to form a path. The initial path will likely be imprecise but you can [fine‑tune](#move-points) the position of any control point later.

   [Upstream media: Diagram illustrating an example path created using the Add Point tool to connect a series of points.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Create-Basic.png)

   

   If you drag the mouse after clicking, [tangents](#control-point-tangents) will be created on that point. Tangents can also be procedurally [added](#add-tangents) to any control point.
	 


4. When finished, click the widget's **Done** button or press <kbd>Enter</kbd>.

## Modify control points

With a [Path2D](../reference/engine/classes/Path2D.md) selected in the [Explorer](../studio/explorer.md) hierarchy, you can modify its individual control points as well as their [tangents](#control-point-tangents).

### Move points

To move an individual control point on a path, enable the **Select** tool (<kbd>V</kbd>) and then click‑and‑drag it to a new position.

[Upstream media: Select tool indicated in the 2D path editor widget.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Widget-Select.png)

[Upstream media: Diagram illustrating how a path control point is moved to a new position by clicking and dragging with the Select tool enabled.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Move-Point.png)

For very specific positioning, select the control point and then, in the [Properties](../studio/properties.md) window, set a new position for the point's [SelectedControlPointData](../reference/engine/classes/Path2D.md) property ([UDim2](https://create.roblox.com/docs/reference/engine/datatypes/UDim2.md%29).

[Upstream media: SelectedControlPointData property of a Path2D instance indicated in the Properties window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Path2D-SelectedControlPointData.png)

Note that a point's position is not absolute, but rather **relative** to the path's parent container. For example, compare a control point 30% from left and 20% from top for a path inside a [ScreenGui](../reference/engine/classes/ScreenGui.md), versus an identical path placed inside a [Frame](../reference/engine/classes/Frame.md) located in the upper‑right corner of the [ScreenGui](../reference/engine/classes/ScreenGui.md).

[Upstream media: Diagram illustrating how the positions of path control points are relative to their parent container.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Control-Point-Relativity.png)

### Add points

New control points can be added to a [Path2D](../reference/engine/classes/Path2D.md) either between two existing points or from either end point using the **Add&nbsp;Point** tool (<kbd>P</kbd>).

[Upstream media: Add Point tool indicated in the 2D path editor widget.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Widget-Add-Point.png)

<GridContainer numColumns="2">
  

    [Upstream media: Diagram illustrating how a control point is added between two existing points using the Add Point tool.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Add-Point-Between.png)
		
Hover anywhere over the path and click to add a control point between two existing points

  

  

    [Upstream media: Diagram illustrating how a control point is added to the end of a path using the Add Point tool.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Add-Point-From-End.png)
		
Click on an end point and then click again to add a control point from that end

  

</GridContainer>



Remember that if you drag the mouse after clicking to add a new control point, [tangents](#control-point-tangents) will be created on that point.



### Delete points

To delete a control point, hover over and right‑click it, then select **Delete&nbsp;Point** from the contextual popup menu.

[Upstream media: Diagram illustrating how a path control point is deleted by right-clicking it and selecting Delete Point.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Delete-Point.png)

### Control point tangents

Control point **tangents** let you create and adjust curves on a path.

[Upstream media: Diagram illustrating a curved path with several tangent control points.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Tangents.png)

#### Add tangents

To add tangents to any control point that doesn't already have tangents:

1. Enable the **Add Tangent** tool in the tooling widget.

   [Upstream media: Add Tangent tool indicated in the 2D path editor widget.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Widget-Add-Tangent.png)

2. Hover over the desired control point, then click to add two [mirrored](#break-and-mirror) tangents (optionally drag after clicking to [adjust](#adjust-tangents) the new tangents).

   [Upstream media: Diagram illustrating how a path control point with tangents is created with the Add Tangent tool.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Add-Tangent.png)

#### Adjust tangents

To adjust existing tangents for an individual control point:

1. Enable the **Select** tool (<kbd>V</kbd>).

   [Upstream media: Select tool indicated in the 2D path editor widget.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Widget-Select.png)

2. Hover over a tangent marker (not the control point), then click‑and‑drag it to a new position. If the tangents are mirrored, the paired tangent point will move in unison.

   [Upstream media: Diagram illustrating how the tangents of a control point are adjusted with the Select tool enabled.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Adjust-Tangent.png)

To manually set a specific [UDim2](../reference/engine/datatypes/UDim2.md) position for a tangent:

1. Enable the **Select** tool (<kbd>V</kbd>) and select the control point.
In the [Properties](../studio/properties.md) window, expand the [SelectedControlPointData](../reference/engine/classes/Path2D.md) field to expose the [LeftTangent](../reference/engine/datatypes/Path2DControlPoint.md) and [RightTangent](../reference/engine/datatypes/Path2DControlPoint.md) properties.

   [Upstream media: LeftTangent and RightTangent properties of a Path2D control point indicated in the Properties window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Path2D-SelectedControlPointData-Expanded.png)

2. Set the position for [LeftTangent](../reference/engine/datatypes/Path2DControlPoint.md) and/or [RightTangent](../reference/engine/datatypes/Path2DControlPoint.md). Note that this will [break the mirrored behavior](#break-and-mirror) of the tangents.

#### Delete tangents

To delete both tangents from a control point, hover over and right-click that point, then select **Clear&nbsp;Tangents** from the contextual popup menu.

[Upstream media: Diagram illustrating how both tangents of a control point are cleared by right-clicking it and selecting Clear Tangents.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Clear-Tangents.png)

To delete just one of the tangents (left or right), hover over and right‑click that tangent's marker, then select **Delete&nbsp;Tangent**.

[Upstream media: Diagram illustrating how one tangent of a control point is deleted by right-clicking it and selecting Delete Tangent.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Delete-Tangent.png)

#### Break and mirror

By default, tangents mirror each other. When you [drag to adjust](#adjust-tangents) one tangent marker, the paired tangent point will move in unison.

[Upstream media: Diagram illustrating how the tangents of a control point are adjusted with the Select tool enabled.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Adjust-Tangent.png)

To "break" the tangents so that each can be moved independently of the other, hover over and right‑click the associated control point, then select **Break&nbsp;Tangents** from the contextual menu. Once broken, you can move each tangent marker without affecting the other.

[Upstream media: Diagram illustrating how the tangents of a control point are broken by right-clicking it and selecting Break Tangents.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Break-Tangents.png)



To re-establish mirror behavior, hover over and right‑click the associated control point, then select **Mirror&nbsp;Tangents** from the contextual menu. Note that you will **not** see an immediate change in the path after re‑establishing mirror behavior, as the system cannot predict which tangent point you want to begin mirroring. Mirror behavior will resume only once you [drag to adjust](#adjust-tangents) one of the tangent markers.



## Path visual properties

You can customize the visual appearance of a [Path2D](../reference/engine/classes/Path2D.md) with the following properties:

<table size="small">
  <thead>
    <tr>
      <th>Property</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[Color3](../reference/engine/classes/Path2D.md)</td>
      <td>Sets the color of the path line.</td>
    </tr>
    <tr>
      <td>[Thickness](../reference/engine/classes/Path2D.md)</td>
      <td>Sets the thickness of the path line, in pixels.</td>
    </tr>
	  <tr>
      <td>[Visible](../reference/engine/classes/Path2D.md)</td>
      <td>Make the path visible or not in both edit and runtime.</td>
    </tr>
		<tr>
      <td>[ZIndex](../reference/engine/classes/Path2D.md)</td>
      <td>Order in which a path renders relative to other GUIs.</td>
    </tr>
  </tbody>
</table>

<GridContainer numColumns="3">
  

    [Upstream media: Diagram illustrating a path with Thickness of 2 and Color3 of (125, 125, 125).](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Thin-Grey.png)
    
Thickness = 2
Color3 = (125, 125, 125)

  

  

    [Upstream media: Diagram illustrating a path with Thickness of 10 and Color3 of (225, 0, 50).](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-Thick-Red.png)
    
Thickness = 10
Color3 = (225, 0, 50)

  

	

    [Upstream media: Diagram illustrating a path layered in front of another using the ZIndex property.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/2D-paths/Path-Example-ZIndex-Layering.png)
    
ZIndex layering

  

</GridContainer>

## Path scripting

Scripting is useful for several path-related workflows. The following examples use methods such as [GetControlPoints()](../reference/engine/classes/Path2D.md) which returns a table of [Path2DControlPoints](../reference/engine/datatypes/Path2DControlPoint.md) and [GetPositionOnCurveArcLength()](../reference/engine/classes/Path2D.md) which returns the [UDim2](../reference/engine/datatypes/UDim2.md) position at a given `t` value along the spline.

```lua title="Arrange UI Objects Across Path"
local parent = script.Parent
local path = parent:FindFirstChildWhichIsA("Path2D")

local function arrangeChildren()
	local segmentCount = #path:GetControlPoints()
	local objectsToArrange = {}

	for _, child in parent:GetChildren() do
		if child:IsA("GuiObject") then
			table.insert(objectsToArrange, child)
		end
	end

	for idx, child in objectsToArrange do
		local t = idx / (#objectsToArrange + 1)
		child.Position = path:GetPositionOnCurveArcLength(t)
	end
end

-- Initially arrange child UI objects across path
arrangeChildren()

-- Listen for children being added/removed to adjust arrangement
parent.ChildAdded:Connect(arrangeChildren)
parent.ChildRemoved:Connect(arrangeChildren)
```

```lua title="Animate UI Object Along Path"
local Tweenservice = game:GetService("TweenService")

local parent = script.Parent
local path = parent:FindFirstChildWhichIsA("Path2D")
local objectToAnimate = parent:FindFirstChildWhichIsA("GuiObject")

local TWEEN_DURATION = 4
local TWEEN_EASING_STYLE = Enum.EasingStyle.Cubic
local TWEEN_EASING_DIRECTION = Enum.EasingDirection.InOut

local pathSampleValue = Instance.new("NumberValue")
local tweenInfo = TweenInfo.new(TWEEN_DURATION, TWEEN_EASING_STYLE, TWEEN_EASING_DIRECTION, 0, true, 2)
local tween = Tweenservice:Create(pathSampleValue, tweenInfo, {Value = 1})

local function onSampleValueChanged()
	objectToAnimate.Position = path:GetPositionOnCurveArcLength(pathSampleValue.Value)
end
pathSampleValue.Changed:Connect(onSampleValueChanged)

tween:Play()
```

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
