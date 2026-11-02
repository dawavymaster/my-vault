---
title: Raycasting — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: workspace/raycasting.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/raycasting.md
license: CC-BY-4.0 prose; MIT code samples
---

# Raycasting

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/raycasting.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

At its most basic level, **raycasting** is the act of sending out an invisible ray from a [Vector3](../reference/engine/datatypes/Vector3.md) point in a specific direction with a defined length. Once cast, you can detect if the ray hits a [BasePart](../reference/engine/classes/BasePart.md) or [Terrain](../reference/engine/classes/Terrain.md) cell.



  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/workspace/raycasting/Laser-Maze.mp4)

  
Lasers are fired by floating orbs, and raycasting determines whether a laser hits a platform. Platforms touched by the lasers are temporarily destroyed.




You can cast a ray with the [WorldRoot:Raycast()](../reference/engine/classes/WorldRoot.md) method ([Workspace:Raycast()](https://create.roblox.com/docs/reference/engine/classes/Workspace.md%29) from a [Vector3](../reference/engine/datatypes/Vector3.md) origin in a [Vector3](../reference/engine/datatypes/Vector3.md) direction.

```lua title="Basic Raycast" highlight="4"
local Workspace = game:GetService("Workspace")

local rayOrigin = Vector3.new(0, 0, 0)
local rayDirection = Vector3.new(0, -100, 0)

local raycastResult = Workspace:Raycast(rayOrigin, rayDirection)
```



When casting a ray, the direction parameter should encompass the desired length of the ray. For instance, if the magnitude of the direction is 10, the resulting ray will also be of length 10. The maximum length is 15,000 studs.



When applicable, you can calculate an unknown directional vector (`rayDirection`) using a known **origin** and **destination**. This is useful when casting a ray between two points that can change, such as from one player character to another.

1. The origin plus a directional vector indicate the ray's destination:

   $\text{rayOrigin} + \text{rayDirection} = \text{rayDestination}$

2. Subtract $\text{rayOrigin}$ from both sides of the equation:

   $\text{rayOrigin} + \text{rayDirection} - \text{rayOrigin} = \text{rayDestination} - \text{rayOrigin}$

3. The ray's direction equals the destination minus the origin:

   $\text{rayDirection} = \text{rayDestination} - \text{rayOrigin}$

```lua highlight="4"
local Workspace = game:GetService("Workspace")

local rayOrigin = Workspace.TestOrigin.Position
local rayDestination = Workspace.TestDestination.Position

local rayDirection = rayDestination - rayOrigin

local raycastResult = Workspace:Raycast(rayOrigin, rayDirection)
```

## Filter options

[WorldRoot:Raycast()](../reference/engine/classes/WorldRoot.md) accepts an optional [RaycastParams](../reference/engine/datatypes/RaycastParams.md) object which tells the raycast to selectively include or exclude certain [BaseParts](../reference/engine/classes/BasePart.md), ignore the **Water** material for [Terrain](../reference/engine/classes/Terrain.md), or use a [collision group](collisions.md#collision-filtering).

<table>
<thead>
   <tr>
     <th>Key</th>
	 <th>Description</th>
   </tr>
</thead>
<tbody>
   <tr>
     <td>`FilterDescendantsInstances`</td>
     <td>`Array` of objects whose descendants are used in filtering raycasting candidates.</td>
   </tr>
   <tr>
     <td>`FilterType`</td>
     <td>[RaycastFilterType](../reference/engine/enums/RaycastFilterType.md) enum which determines how the `FilterDescendantsInstances` array is used in the raycast operation.<ul><li>[Exclude](../reference/engine/enums/RaycastFilterType.md) &mdash; Every [BasePart](../reference/engine/classes/BasePart.md) is considered **except** those that are descendants of objects in the array.</li><li>[Include](../reference/engine/enums/RaycastFilterType.md) &mdash; Only [BaseParts](../reference/engine/classes/BasePart.md) that are descendants of objects in the array are considered.</li></ul></td>
   </tr>
   <tr>
     <td>`IgnoreWater`</td>
     <td>Boolean which determines whether the **Water** material is considered when raycasting against [Terrain](../reference/engine/classes/Terrain.md).</td>
   </tr>
   <tr>
     <td>`CollisionGroup`</td>
     <td>String name of the [collision group](collisions.md#collision-filtering) used for the raycasting operation.</td>
   </tr>
</tbody>
</table>

```lua title="Raycast Filtering" highlight="4-7,9"
local Workspace = game:GetService("Workspace")

local rayOrigin = Vector3.zero
local rayDirection = Vector3.new(0, -100, 0)

local raycastParams = RaycastParams.new()
raycastParams.FilterDescendantsInstances = {script.Parent}
raycastParams.FilterType = Enum.RaycastFilterType.Exclude
raycastParams.IgnoreWater = true

local raycastResult = Workspace:Raycast(rayOrigin, rayDirection, raycastParams)
```

## Hit detection

If the raycasting operation hits an eligible [BasePart](../reference/engine/classes/BasePart.md) or [Terrain](../reference/engine/classes/Terrain.md) cell, a [RaycastResult](../reference/engine/datatypes/RaycastResult.md) object is returned containing the results. To test for a hit, confirm that the result is not `nil` and utilize the following properties as needed.

<table>
<thead>
   <tr>
     <th>Property</th>
	 <th>Description</th>
   </tr>
</thead>
<tbody>
   <tr>
     <td>[Instance](../reference/engine/classes/Instance.md)</td>
     <td>The [BasePart](../reference/engine/classes/BasePart.md) or [Terrain](../reference/engine/classes/Terrain.md) cell that the ray intersected.</td>
   </tr>
   <tr>
     <td>`Position`</td>
     <td>[Vector3](../reference/engine/datatypes/Vector3.md) position of the intersection between the ray and the [Instance](../reference/engine/classes/Instance.md).</td>
   </tr>
   <tr>
     <td>`Distance`</td>
     <td>Distance between the ray origin and intersection point.</td>
   </tr>
   <tr>
     <td>`Material`</td>
     <td>The [Material](../reference/engine/enums/Material.md) of the [BasePart](../reference/engine/classes/BasePart.md) or [Terrain](../reference/engine/classes/Terrain.md) at the intersection point.</td>
   </tr>
   <tr>
     <td>`Normal`</td>
     <td>[Vector3](../reference/engine/datatypes/Vector3.md) of the normal vector of the intersected face.</td>
   </tr>
</tbody>
</table>



When used in a place with [instance streaming](streaming/index.md) enabled, a client may not have streamed in distant [BaseParts](../reference/engine/classes/BasePart.md), so a raycast may not detect a hit. Additionally, low-detail "imposter" [Terrain](../reference/engine/classes/Terrain.md) and [Models](../reference/engine/classes/Model.md) generated by the streaming system are purely visual and are not eligible raycast targets.





You can exempt any [BasePart](../reference/engine/classes/BasePart.md) from hit detection by setting its [BasePart.CanQuery](../reference/engine/classes/BasePart.md) property to `false`.



```lua title="Raycast Hit Detection" highlight="7-11"
local Workspace = game:GetService("Workspace")

local rayOrigin = Vector3.zero
local rayDirection = Vector3.new(0, -100, 0)

local raycastResult = Workspace:Raycast(rayOrigin, rayDirection)

if raycastResult then
	print("Instance:", raycastResult.Instance)
	print("Position:", raycastResult.Position)
	print("Distance:", raycastResult.Distance)
	print("Material:", raycastResult.Material)
	print("Normal:", raycastResult.Normal)
else
	warn("No raycast result!")
end
```

Related: [Subject index](../../Indexes/workspace.md) · [Reference home](../../INDEX.md)
