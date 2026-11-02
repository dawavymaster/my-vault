---
title: Solid modeling — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: parts/solid-modeling.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/solid-modeling.md
license: CC-BY-4.0 prose; MIT code samples
---

# Solid modeling

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/solid-modeling.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import BetaAlert from '../includes/beta-features/beta-alert.md'

**Solid modeling** is the process of joining [BaseParts](../reference/engine/classes/BasePart.md) together in unique ways to form more complex shapes. This includes the boolean operations [union](#union), [intersection](#intersect), and [subtraction](#negate) which are commonly known as Constructive Solid Geometry (CSG). You can perform solid modeling in Studio, [plugins](../studio/plugins.md), and [in‑game](#in-game-solid-modeling) on both the server and client.

In addition to boolean CSG, solid modeling also supports meshes, as long as they are [watertight](#watertight-geometry), and operations like **sweep** and **fragment** that let you and your players slice, cut, and shatter geometry for unique gameplay interactions.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/SweepPart-Crinkle.jpg)
    
[MeshPart](../reference/engine/classes/MeshPart.md) created with [SweepPartAsync()](../reference/engine/classes/GeometryService.md)

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Fragment-Bridge.jpg)
    
[MeshPart](../reference/engine/classes/MeshPart.md) broken with [FragmentAsync()](../reference/engine/classes/GeometryService.md)

  

</GridContainer>

<BetaAlert betaName="Solid Modeling On Meshes" leadIn="Performing CSG on meshes and using the sweep and fragment operations are only available by enabling the beta feature through " leadOut="." components={props.components} />

## Watertight geometry

Solid modeling operations can only work with **watertight** geometry. In technical terms, a mesh being watertight means that it's closed, manifold, and non-self-intersecting. These terms have strict definitions, but here are some simple rules:

- Each **face** must have an "inside" side and an "outside" side. These are determined by the face's winding order, which is the order of its three vertices.
- Each **edge** must be shared by exactly two triangles. This means there cannot be any holes in the mesh because the edges around the rim of a hole would only have one triangle.
- Faces cannot pass through other faces.
- Adjacent triangles must agree on which side is the "outside" side.
- Each **vertex** must have exactly one fan of adjacent triangles.

Each of the following examples is **non-watertight** for the noted reason:



	

		

			[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Not-Watertight-A.png)
      

			Mesh is not closed
			

		

	

	

		

			[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Not-Watertight-B.png)
      

			Self-intersecting
			

		

	

	

		

			[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Not-Watertight-C.png)
      

			Shares an edge
			

		

	

	

		

			[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Not-Watertight-D.png)
      

			Shares a vertex
			

		

	




<BaseAccordion>



Repairing non-watertight meshes






The solid modeling system is able to automatically repair specific small issues with a mesh, but in general, API calls will fail if the mesh is not watertight. There's no one-size-fits-all way to repair an existing non-watertight mesh, but there are several Blender plugins which can help, such as [3D Print Toolbox](https://extensions.blender.org/add-ons/print3d-toolbox) and [Mesh Repair Tools](https://extensions.blender.org/add-ons/mesh-repair-tools). As another option, [Meshlab](https://www.meshlab.net) also has very useful tools built-in to try and make the mesh manifold, which is the main requirement for a mesh being watertight.

One way to see that a mesh will be extremely difficult to make watertight is to look at it in Studio from all angles, then try enabling and disabling the mesh's [MeshPart.DoubleSided](../reference/engine/classes/MeshPart.md) property. If you can see any difference, then the mesh is just a shell and the tools mentioned above won't work because they cannot guess what space is inside versus outside the mesh. However, if all you want is a thin mesh and it isn't important to keep the mesh's dimensions exactly the same, you can use Blender's [Solidify modifier](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/solidify.html) to slightly thicken the shell into a watertight mesh.



	

		

			[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/DoubleSided-Diff-1.png)
		
[DoubleSided](../reference/engine/classes/MeshPart.md) = `false`

		

	

	

		

			[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/DoubleSided-Diff-2.png)
		
[DoubleSided](../reference/engine/classes/MeshPart.md) = `true`

		

	






</BaseAccordion>

## Solid modeling in Studio

You can perform three basic boolean operations using four tools within the **Model** tab toolbar.

[Upstream media: Solid modeling tools highlighted in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Solid-Modeling.png)

<table>
  <thead>
    <tr>
      <th>Tool</th>
	    <th>Shortcut</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[Union](#union)</td>
	    <td><kbd>Shift</kbd><kbd>Ctrl</kbd><kbd>G</kbd>&nbsp;(Windows)
<kbd>Shift</kbd><kbd>⌘</kbd><kbd>G</kbd> (Mac)</td>
      <td>Join two or more parts together to form a single solid union.</td>
    </tr>
	<tr>
      <td>[Intersect](#intersect)</td>
	    <td><kbd>Shift</kbd><kbd>Ctrl</kbd><kbd>I</kbd>&nbsp;(Windows)
<kbd>Shift</kbd><kbd>⌘</kbd><kbd>I</kbd> (Mac)</td>
      <td>Intersect overlapping parts into a single solid intersection.</td>
    </tr>
    <tr>
      <td>[Separate](#separate)</td>
	    <td><kbd>Shift</kbd><kbd>Ctrl</kbd><kbd>U</kbd>&nbsp;(Windows)
<kbd>Shift</kbd><kbd>⌘</kbd><kbd>U</kbd> (Mac)</td>
      <td>Separate the union or intersection back into its individual parts.</td>
    </tr>
    <tr>
      <td>[Negate](#negate)</td>
	    <td><kbd>Shift</kbd><kbd>Ctrl</kbd><kbd>N</kbd>&nbsp;(Windows)
<kbd>Shift</kbd><kbd>⌘</kbd><kbd>N</kbd> (Mac)</td>
      <td>Negate parts, useful for making holes and indentations.</td>
    </tr>
  </tbody>
</table>

### Union

The **Union** tool joins two or more parts together to form a single solid [UnionOperation](../reference/engine/classes/UnionOperation.md).

<GridContainer numColumns="2">
  

    [Upstream media: A block and a cylinder.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Union-Before.png)
    
Individual parts

  

  

    [Upstream media: A block and a cylinder combined into one object.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Union-After.png)
    
Union result

  

</GridContainer>

To combine parts together into a union:

1. Select all parts that you want to join together.
2. Click the **Union** button. All of the parts combine into one solid [UnionOperation](../reference/engine/classes/UnionOperation.md) with the name **Union**.

### Intersect

The **Intersect** tool intersects overlapping parts into a single solid [IntersectOperation](../reference/engine/classes/IntersectOperation.md).

<GridContainer numColumns="2">
  

    [Upstream media: A block and a cylinder.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Intersect-Before.png)
    
Individual parts

  

  

    [Upstream media: A block and a cylinder combined into one object.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Intersect-After.png)
    
Intersect result

  

</GridContainer>

To intersect overlapping parts together:

1. Select all parts that you want to intersect.
2. Click the **Intersect** button. All of the parts combine into one solid [IntersectOperation](../reference/engine/classes/IntersectOperation.md) with the name **Intersection**.

### Negate

The **Negate** tool negates a part so that when it's [unioned with another part](#union), the shape of the negated part is **subtracted** from the other part.

<GridContainer numColumns="2">
  

    [Upstream media: A block and a cylinder.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Subtract-Before.png)
    
Block and negated cylinder

  

  

    [Upstream media: A block and a cylinder combined into one object.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Subtract-After.png)
    
Subtract result

  

</GridContainer>

To subtract a part from other overlapping parts:

1. Select the part you want to negate from other parts.
1. Click **Negate**. The part becomes translucent with a reddish tint to indicate its state.
1. Select both the negated part and the parts you want to subtract it from.
1. Click **Union**. The negated part is cut out from the included overlapping parts.

### Separate

The **Separate** tool separates a [UnionOperation](../reference/engine/classes/UnionOperation.md) back into its individual parts, essentially serving as an "undo" tool for unions and intersections.

To separate a union or intersection back into individual parts:

1. Select the union or intersection.
1. Click **Separate**. The parts separate back into their original form.

## In-game solid modeling

You can also perform solid modeling operations while a game is running or from a [plugin](../studio/plugins.md) through [GeometryService](../reference/engine/classes/GeometryService.md) methods.



In-game solid modeling operations are asynchronous, meaning they can impact performance. For best results, you should not perform a large series of calls such as [UnionAsync()](../reference/engine/classes/GeometryService.md) in quick succession.



### Core operations

Similar to Studio's built-in operation tools, you can use [GeometryService](../reference/engine/classes/GeometryService.md) methods like [UnionAsync()](../reference/engine/classes/GeometryService.md), [IntersectAsync()](../reference/engine/classes/GeometryService.md), and [SubtractAsync()](../reference/engine/classes/GeometryService.md)to perform basic boolean operations. For example, the following script uses [SubtractAsync()](../reference/engine/classes/GeometryService.md)to subtract the volume of one part from another.

```lua title="Subtract One Part From Another"
local GeometryService = game:GetService("GeometryService")

local mainPart = Instance.new("Part")
local otherPart = Instance.new("Part")
otherPart.Position = Vector3.new(1, 0.5, 1)

local success, newParts = pcall(function()
	return GeometryService:SubtractAsync(mainPart, {otherPart})
end)
if success and newParts then
	for _, newPart in pairs(newParts) do
		newPart.Parent = workspace
	end
end
```

To further demonstrate, the next code sample combines the geometry of `mainPart` and the parts in the `otherParts` array, then it destroys the original parts involved in the operation. You can replace the call to [UnionAsync()](../reference/engine/classes/GeometryService.md) with [IntersectAsync()](../reference/engine/classes/GeometryService.md) or [SubtractAsync()](../reference/engine/classes/GeometryService.md) to perform the other boolean operations.

```lua title="Combine Geometry of Multiple Parts"
local GeometryService = game:GetService("GeometryService")

local mainPart = workspace.BlueBlock
local otherParts = { workspace.PurpleCylinder }

local options = {
	CollisionFidelity = Enum.CollisionFidelity.Default,
	RenderFidelity = Enum.RenderFidelity.Automatic,
	SplitApart = false
}

local success, newParts = pcall(function()
	return GeometryService:UnionAsync(mainPart, otherParts, options)
end)

if success and newParts then
	-- Loop through resulting parts to reparent/reposition
	for _, newPart in pairs(newParts) do
		newPart.Parent = mainPart.Parent
		newPart.CFrame = mainPart.CFrame
		newPart.Anchored = mainPart.Anchored
	end

	-- Destroy original parts
	mainPart.Parent = nil
	mainPart:Destroy()
	for _, otherPart in pairs(otherParts) do
		otherPart.Parent = nil
		otherPart:Destroy()
	end
end
```

While there is no engine-level method for part **negation**, you can add the `rbxNegate` tag within a script or [plugin](../studio/plugins.md) to perform negation equivalent to Studio's [Negate](#negate) toolbar button.

```lua title="Part Negation via Script"
local CollectionService = game:GetService("CollectionService")

CollectionService:AddTag(workspace.Part, "rbxNegate")
```

<BaseAccordion>



Migrating from BasePart CSG Functions






Compared to [BasePart:UnionAsync()](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29/%5BBasePart%3AIntersectAsync%28%29%5D%28../reference/engine/classes/BasePart.md%29/%5BBasePart%3ASubtractAsync%28%29%5D%28../reference/engine/classes/BasePart), the [GeometryService](../reference/engine/classes/GeometryService.md) methods differ as follows:

- The output is an array of instances rather than a single instance.
- The input parts do not need to be parented to the scene, allowing for background operations.
- When the `SplitApart` option is set to `true` (default), each distinct body will be returned in its own [PartOperation](https://create.roblox.com/docs/reference/engine/classes/PartOperation.md%29/%5BMeshPart%5D%28../reference/engine/classes/MeshPart).
- All the returned parts are in the coordinate space of the main part, so their [PVInstance.Origin](../reference/engine/classes/PVInstance.md) positions are the same as the main part's. This keeps the vertices of the mesh in the same position relative to the object as before the operation, but it does also mean the `(0, 0, 0)` of a returned part is not necessarily at the center of its body.



</BaseAccordion>

### Sweep part

<BetaAlert betaName="Solid Modeling On Meshes" leadIn="This workflow is only available by enabling the feature through " leadOut="." components={props.components} />

The [SweepPartAsync()](../reference/engine/classes/GeometryService.md) method creates a [MeshPart](../reference/engine/classes/MeshPart.md) which has the shape of the input part dragged through a given set of [CFrame](../reference/engine/datatypes/CFrame.md) positions. This method can be very useful for performing slicing and cutting interactions.

The input can be a [Part](../reference/engine/classes/Part.md), [PartOperation](../reference/engine/classes/PartOperation.md), or [MeshPart](../reference/engine/classes/MeshPart.md). The result's shape is defined as the union of the convex hulls of each adjacent pair of [CFrames](../reference/engine/datatypes/CFrame.md); if only a single [CFrame](../reference/engine/datatypes/CFrame.md) is provided, the result will be a convex hull of the input part.

To demonstrate how this method works, the following code sample sweeps a ball through a set of [CFrame](../reference/engine/datatypes/CFrame.md) positions to create a spiral:

```lua title="Sweep Part Along Spiral"
local GeometryService = game:GetService("GeometryService")

local inputPart = Instance.new("Part")
inputPart.Shape = Enum.PartType.Ball

local cframeList = {}
for i = 1, 50 do
	local rotation = CFrame.Angles(0, i * 0.5, 0)
	local position = Vector3.new(0, i * 0.1, -1)
	table.insert(cframeList, rotation * CFrame.new(position))
end

local success, sweptPart = pcall(function()
	return GeometryService:SweepPartAsync(inputPart, cframeList)
end)
if success and sweptPart then
	sweptPart.Parent = workspace
end
```

[Upstream media: A spiral shape created by sweeping a sphere.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/SweepPart-Spring.jpg)

<BaseAccordion>



Slicing gameplay using sweep






[Upstream media: A translucent curved shape subtracted from a block.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/SweepPart-Slice.png)

This examples uses [SweepPartAsync()](../reference/engine/classes/GeometryService.md) to achieve a sword or laser gun slice gameplay feature, where the movement of the sword is based on the player's mouse position. The user's mouse movement is recorded as a list of [CFrames](../reference/engine/datatypes/CFrame.md), [SweepPartAsync()](../reference/engine/classes/GeometryService.md) builds a slice mesh from this data, then the slice mesh is subtracted from the part which was hit.

To get this example running in Studio:

1. Create the following [Script](../reference/engine/classes/Script.md) in [ServerScriptService](../reference/engine/classes/ServerScriptService.md) to perform all of the solid modeling operations.

   ```lua highlight="6"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")
   local GeometryService = game:GetService("GeometryService")
   local DrawCurveEvent = ReplicatedStorage:WaitForChild("DrawCurveEvent")

   DrawCurveEvent.OnServerEvent:Connect(function(player, cframeList, hitInstance)
	   local blade = Instance.new("Part")
	   blade.Size = Vector3.new(0.2, 0.2, 15.0)

	   local success, sweptPart = pcall(function()
		   return GeometryService:SweepPartAsync(blade, cframeList)
	   end)

	   if success and sweptPart then
		   -- Visualize the sweep
		   sweptPart.Parent = workspace
		   sweptPart.Transparency = 0.5
		   sweptPart.Anchored = true
		   sweptPart.CanQuery = false
		
		   -- Subtract the sweep from the hit instance
		   local subtractSuccess, newParts = pcall(function()
			   return GeometryService:SubtractAsync(hitInstance, {sweptPart})
		   end)
		   if subtractSuccess and newParts then
			   for _, newPart in pairs(newParts) do
				   newPart.Parent = hitInstance.Parent
				   newPart.Anchored = true
			   end
			   hitInstance:Destroy()
		   end
	   end
   end)
   ```

1. Create the following [LocalScript](../reference/engine/classes/LocalScript.md) in [StarterPlayerScripts](../reference/engine/classes/StarterPlayerScripts.md) to handle user input.

   ```lua highlight="6"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")
   local GeometryService = game:GetService("GeometryService")
   local DrawCurveEvent = ReplicatedStorage:WaitForChild("DrawCurveEvent")

   DrawCurveEvent.OnServerEvent:Connect(function(player, cframeList, hitInstance)
	   local blade = Instance.new("Part")
	   blade.Size = Vector3.new(0.2, 0.2, 15.0)

	   local success, sweptPart = pcall(function()
		   return GeometryService:SweepPartAsync(blade, cframeList)
	   end)

	   if success and sweptPart then
		   -- Visualize the sweep
		   sweptPart.Parent = workspace
		   sweptPart.Transparency = 0.5
		   sweptPart.Anchored = true
		   sweptPart.CanQuery = false
		
		   -- Subtract the sweep from the hit instance
		   local subtractSuccess, newParts = pcall(function()
			  r eturn GeometryService:SubtractAsync(hitInstance, {sweptPart})
		   end)
		   if subtractSuccess and newParts then
			   for _, newPart in pairs(newParts) do
				   newPart.Parent = hitInstance.Parent
				   newPart.Anchored = true
			   end
			   hitInstance:Destroy()
		   end
	   end
   end)
   ```

1. Create a [RemoteEvent](../reference/engine/classes/RemoteEvent.md) in [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md) named `DrawCurveEvent`.



</BaseAccordion>

### Fragment

<BetaAlert betaName="Solid Modeling On Meshes" leadIn="This workflow is only available by enabling the feature through " leadOut="." components={props.components} />

The [FragmentAsync()](../reference/engine/classes/GeometryService.md) and [GenerateFragmentSites()](../reference/engine/classes/GeometryService.md) methods let you shatter a part into pieces with natural-looking shapes. [FragmentAsync()](../reference/engine/classes/GeometryService.md) uses [voronoi](https://en.wikipedia.org/wiki/Voronoi_diagram) decomposition to divide a single part into multiple [MeshPart](../reference/engine/classes/MeshPart.md) instances according to the pattern of points passed in, while [GenerateFragmentSites()](../reference/engine/classes/GeometryService.md) is a helper method which generates points known as voronoi sites to pass into [FragmentAsync()](../reference/engine/classes/GeometryService.md).

The following code sample generates voronoi sites to fragment a block part:

```lua highlight="6"
local GeometryService = game:GetService("GeometryService")

local inputPart = Instance.new("Part")
inputPart.Position = Vector3.new(0, 0.7, 20)

local sites = GeometryService:GenerateFragmentSites(inputPart)

local success, fragments = pcall(function()
	return GeometryService:FragmentAsync(inputPart, sites)
end)
if success and fragments then
  for _, item in fragments do
		local instance = item.Instance
		instance.Parent = workspace
	end
end
```

[Upstream media: A block smashed into pieces.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Fragment-Simple-Block.jpg)



Keep in mind that the number of small pieces created can be massive. If you give users the freedom to fragment objects, you need a system in place for cleaning up the pieces, such as removing them after some amount of time using the [Debris](../reference/engine/classes/Debris.md) service. In addition, you can create your own lists of sites manually rather than using [GenerateFragmentSites()](../reference/engine/classes/GeometryService.md), but it can take 50+ lines of Luau to generate well-behaved points.



<BaseAccordion>



Localized fragment at a given position






[Upstream media: A block with the corner fragmented in pieces.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Fragment-Localized.jpg)

The following script fragments an area of a part, given by a position and radius. The position might commonly come from a physical collision or a raycast from a player.

The first element of the site array which [GenerateFragmentSites()](../reference/engine/classes/GeometryService.md) generates will be an inner array of all the sites which are outside the requested `radius`. If you want to do something specific to the remaining 'unshattered portion' of the part, you can find that portion by checking `fragments[i].Index == 1` when looping over the results of [FragmentAsync()](../reference/engine/classes/GeometryService.md).

```lua highlight="6"
local GeometryService = game:GetService("GeometryService")

local function fragmentAtPosition(player, part, contactPoint, radius)
	local allSites = GeometryService:GenerateFragmentSites(part, {Origin = contactPoint, Radius = radius})

	local success, fragments = pcall(function()
		return GeometryService:FragmentAsync(part, allSites)
	end)
	if not success then
		warn("Failed to Fracture:"..tostring(fragments))
		return
	end

	local decals = {}
	for _,child in pairs(part:GetChildren()) do
		if child:IsA("Decal") or child:IsA("SurfaceAppearance") then
			table.insert(decals,child)
		end
	end
	
	for i = 1, #fragments do
		local fragment = fragments[i].Instance
		if fragment == nil then
			continue
		end
		
		for _,d in pairs(decals) do
			local d2 = d:Clone()
			d2.Parent = fragment
		end

		fragment.Anchored = false
		fragment.Parent = part.Parent
		fragment:SetNetworkOwner(player)
	end

	if #fragments ~= 0  then
		part:Destroy()
	end
	
	return fragments
end
```



</BaseAccordion>

<BaseAccordion>



Fragment within an area defined by another part





The following script breaks fragments off the first part within a shape defined by using a second part as a stencil. Only voronoi sites within the second part will result in separate pieces. All other sites will have their cells combined into a single part.

<GridContainer numColumns="2">
  

    [Upstream media: Stencil in the shape of the Roblox Studio logo](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Fragment-Stencil-Before.jpg)
    
Part (dark grey) and stencil part

  

  

    [Upstream media: Results of a fragment in the shape of a stencil](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Fragment-Stencil-After.jpg)
    
Fragment script result

  

</GridContainer>

```lua highlight="6"
local GeometryService = game:GetService("GeometryService")

local function fragmentWithinStencil(player, part)
	local overlapParams = OverlapParams.new()
	overlapParams.FilterType = Enum.RaycastFilterType.Include
	overlapParams.FilterDescendantsInstances = {workspace.Stencil}
	overlapParams.RespectCanCollide = false
	
	local sensor = Instance.new("Part")
	sensor.Size = Vector3.new(0.01, 0.01, 0.01)
	
	local allSites = GeometryService:GenerateFragmentSites(part, {SiteSpacing = 0.9})

	local fragmentSites = {}
	local mainPartSites = {}
	for _, site in ipairs(allSites) do
		sensor.CFrame = CFrame.new(site)
		local partsFound = workspace:GetPartsInPart(sensor, overlapParams)

		if #partsFound > 0 then
			table.insert(fragmentSites, site)
		else
			table.insert(mainPartSites, site)
		end
	end

	local sortedSites = fragmentSites
	table.insert(sortedSites, mainPartSites)

	workspace.Stencil:Destroy()

	local success, fragments = pcall(function()
		return GeometryService:FragmentAsync(part, sortedSites, {SplitApart = false})
	end)
	if not success then
		warn("Failed to Fracture:"..tostring(fragments))
		return
	end
	
	local decals = {}
	for _,child in pairs(part:GetChildren()) do
		if child:IsA("Decal") or child:IsA("SurfaceAppearance") then
			table.insert(decals,child)
		end
	end
	
	for i = 1, #fragments do
		local fragment = fragments[i].Instance
		if fragment == nil then
			continue
		end
		
		for _,d in pairs(decals) do
			local d2 = d:Clone()
			d2.Parent = fragment
		end

		fragment.Anchored = false
		fragment.Parent = part.Parent
		fragment:SetNetworkOwner(player)
	end

	if #fragments ~= 0  then
		part:Destroy()
	end
	
	return fragments
end
```



</BaseAccordion>

<BaseAccordion>



Fragment multiple parts and hide the original part boundaries





The following script is a much more niche use case, but it demonstrates the power of the index data which is returned from [FragmentAsync()](../reference/engine/classes/GeometryService.md).

For example, many places contain buildings formed from multiple non-unioned block parts. If a grenade, cannonball, or sledgehammer were to damage it, you would want all of the wall parts to be fragmented. This script fragments all of the nearby parts, then unions the fragments of different parts together to completely hide the seams.

This involves multiple `Async()` operations, so it may not be suitable for use in-game as an instant response to user input, such as a sledgehammer tool.

<GridContainer numColumns="2">
  

    [Upstream media: A row of blocks](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Fragment-Multiple-Before.jpg)
    
A row of blocks

  

  

    [Upstream media: A row of blocks fragmented](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/Fragment-Multiple-After.jpg)
    
Each piece may originate from multiple input parts

  

</GridContainer>

```lua highlight="6"
local GeometryService = game:GetService("GeometryService")

local function fragmentCrossPart(player, part, contactPoint, radius)
	local allSites = GeometryService:GenerateFragmentSites(part, {Origin = contactPoint, Radius = radius})

	local fragmentsSorted = {}
	for i = 1, #allSites do
		fragmentsSorted[i] = {}
	end
	
	local partsFound = workspace:GetPartBoundsInRadius(contactPoint, radius)
	for i, part in ipairs(partsFound) do

		local success, fragments = pcall(function()
			return GeometryService:FragmentAsync(part, allSites)
		end)
		if not success then
			warn("Failed to Fracture:"..tostring(fragments))
			return
		end
		
		for i = 1, #fragments do
			local fragment = fragments[i].Instance
			local siteIndex = fragments[i].Index
			if fragment == nil or siteIndex == nil then
				continue
			end
			
			table.insert(fragmentsSorted[siteIndex], fragment)
		end
	end
	
	for i = 1, #fragmentsSorted do
		local fragmentList = fragmentsSorted[i]
		if #fragmentList == 0 then
			continue
		end
		
		if #fragmentList == 1 then
			local fragment = fragmentList[1]
			fragment.Anchored = false
			fragment.Parent = part.Parent
			fragment:SetNetworkOwner(player)
			continue
		end
		
		if i == #allSites then
			for j = 1, #fragmentList do
				local fragment = fragmentList[j]
				fragment.Parent = part.Parent
				fragment.Anchored = true
			end
			continue
		end
		
		local mainPart = fragmentList[1]
		local otherParts = {}
		for j = 2, #fragmentList do
			table.insert(otherParts, fragmentList[j])
		end
		
		local success, results = pcall(function()
			return GeometryService:UnionAsync(mainPart, otherParts)
		end)
		if not success then
			warn("Failed to Union:"..tostring(results))
			return
		end
		
		for j = 1, #results do
			results[j].Parent = part.Parent
			results[j].Anchored = false
			results[j]:SetNetworkOwner(player)
		end
	end
	
	for i, part in ipairs(partsFound) do
		part:Destroy()
	end
end
```



</BaseAccordion>

<BaseAccordion>



Customizable Luau GenerateFragmentSites()





The following script is a nearly identical Luau replacement for [GenerateFragmentSites()](../reference/engine/classes/GeometryService.md). If you want similar behavior to [GenerateFragmentSites()](../reference/engine/classes/GeometryService.md) but want to make slight changes, you can use this as a starting point.

It uses a jittered grid of points, and guarantees that the fragmented area is well behaved, unlike fully random points.

```lua highlight="6"
local function generateFragmentSites(part: BasePart, siteSpacing: number?, origin: Vector3?, radius: number?): {Vector3}
	local RANDOMNESS_MULTIPLIER = 1.0 -- Use this to adjust the amount of jitter
	
	if (origin and not radius) or (radius and not origin) then
		warn("Either both origin and radius should be provided, or neither.")
		return {}
	end
	
	local isLocalized = (radius ~= nil) -- isLocalized means don't fracture the whole part, just a section.
	local partCFrame = part.ExtentsCFrame
	local gridDimensions: Vector3
	local localGridCenter: Vector3
	
	local spacing
	if siteSpacing then
		spacing = siteSpacing
	elseif isLocalized then
		spacing = radius * 0.5
	else
		local partSize = part.Size
		local volume = partSize.X * partSize.Y * partSize.Z
		spacing = (volume / 5) ^ (1/3)
	end
	
	if isLocalized then
		local localOrigin = partCFrame:PointToObjectSpace(origin)
		local gridSize = math.ceil(radius * 2 / spacing) + 3
		gridDimensions = Vector3.new(gridSize, gridSize, gridSize)
		localGridCenter = localOrigin
	else
		local partSize: Vector3 = part.Size
		local xCount = math.ceil(partSize.X / spacing)
		local yCount = math.ceil(partSize.Y / spacing)
		local zCount = math.ceil(partSize.Z / spacing)

		gridDimensions = Vector3.new(xCount, yCount, zCount)
		localGridCenter = Vector3.zero
	end
	
	local totalGridSize = gridDimensions * spacing
	local halfCell = Vector3.new(spacing, spacing, spacing) * 0.5
	local localStartOffset = localGridCenter - (totalGridSize * 0.5) + halfCell
	
	local innerJitter = spacing * 0.5 * RANDOMNESS_MULTIPLIER
	local outerJitter = math.min(spacing * 0.5 * 0.866, innerJitter)

	local sitesFlatList = {}

	for x = 0, gridDimensions.X - 1 do
		for y = 0, gridDimensions.Y - 1 do
			for z = 0, gridDimensions.Z - 1 do

				local isOuterShell =
					x == 0 or x == gridDimensions.X - 1 or
					y == 0 or y == gridDimensions.Y - 1 or
					z == 0 or z == gridDimensions.Z - 1
				local jitterAmount = if (isOuterShell and isLocalized) then outerJitter else innerJitter
				
				local jitterOffset = Vector3.new(
					(math.random() - 0.5) * 2 * jitterAmount,
					(math.random() - 0.5) * 2 * jitterAmount,
					(math.random() - 0.5) * 2 * jitterAmount
				)

				local offsetInGrid = Vector3.new(x, y, z) * spacing

				table.insert(sitesFlatList, localStartOffset + offsetInGrid + jitterOffset)
			end
		end
	end

	local sitesListFinal = {}
	
	if isLocalized then
		local mainPartSites = {}

		for _, localSite in ipairs(sitesFlatList) do
			local worldSite = partCFrame * localSite
			local distance = (worldSite - origin).Magnitude
			if distance < radius then
				table.insert(sitesListFinal, worldSite)
			else
				table.insert(mainPartSites, worldSite)
			end
		end

		table.insert(sitesListFinal, 1, mainPartSites)
	else
		for _, localSite in ipairs(sitesFlatList) do
			local worldSite = partCFrame * localSite
			table.insert(sitesListFinal, worldSite)
		end
	end
	
	return sitesListFinal
end
```



</BaseAccordion>

### Preserve constraints

If an input part has constraints or attachments that you want to preserve, you can transfer them over to the resulting parts. It can be tedious to figure out which output part a constraint should be attached to, so it's recommended to use [CalculateConstraintsToPreserve()](../reference/engine/classes/GeometryService.md) to generate a table of recommendations which you can loop over and apply.

To demonstrate, the following code sample performs a subtract operation, loops through the resulting parts to reparent and reposition the resulting parts, then calculates a table of constraints and attachments to either preserve or drop before destroying all original parts.

```lua highlight="6"
local GeometryService = game:GetService("GeometryService")

local mainPart = workspace.PurpleBlock
local otherParts = { workspace.BlueBlock }

local options = {
	CollisionFidelity = Enum.CollisionFidelity.Default,
	RenderFidelity = Enum.RenderFidelity.Automatic,
	SplitApart = true,
}

local constraintOptions = {
	tolerance = 0.1,
	weldConstraintPreserve = Enum.WeldConstraintPreserve.All,
	dropAttachmentsWithoutConstraints = false,
}

-- Perform subtract operation in pcall() since it's asynchronous
local success, newParts = pcall(function()
	return GeometryService:SubtractAsync(mainPart, otherParts, options)
end)

if success and newParts then
	-- Loop through resulting parts to reparent/reposition
	for _, newPart in pairs(newParts) do
		newPart.Parent = mainPart.Parent
		newPart.CFrame = mainPart.CFrame
		newPart.Anchored = mainPart.Anchored
	end

	-- Calculate constraints/attachments to either preserve or drop
	local recommendedTable = GeometryService:CalculateConstraintsToPreserve(mainPart, newParts, constraintOptions)

	-- Preserve constraints/attachments based on recommended table
	for _, item in pairs(recommendedTable) do
		if item.Attachment then
			item.Attachment.Parent = item.AttachmentParent
			if item.Constraint then
				item.Constraint.Parent = item.ConstraintParent
			end
		elseif item.NoCollisionConstraint then
			local newNoCollision = Instance.new("NoCollisionConstraint")
			newNoCollision.Part0 = item.NoCollisionPart0
			newNoCollision.Part1 = item.NoCollisionPart1
			newNoCollision.Parent = item.NoCollisionParent
		elseif item.WeldConstraint then
			local newWeldConstraint = Instance.new("WeldConstraint")
			newWeldConstraint.Part0 = item.WeldConstraintPart0
			newWeldConstraint.Part1 = item.WeldConstraintPart1
			newWeldConstraint.Parent = item.WeldConstraintParent
		end
	end

	-- Destroy original parts
	mainPart.Parent = nil
	mainPart:Destroy()
	for _, otherPart in pairs(otherParts) do
		otherPart.Parent = nil
		otherPart:Destroy()
	end
end
```

## Solid modeling results

### Behavior details



In this section, the term "main part" refers to either the first part you select while solid modeling in Studio, or the first argument while solid modeling in-game.



- The original parts remain intact following a successful operation, and the returned parts have no set [Parent](../reference/engine/classes/Instance.md). In most cases, it's recommended to parent the returned part(s) to the same place as the main part, then [Destroy()](../reference/engine/classes/Instance.md) the original parts.

- If the main part is moving during the calculation of the operation, you can set the resulting parts to the updated [CFrame](../reference/engine/datatypes/CFrame.md) of the main part, since the returned parts are in the same coordinate space as the main part.

- If a solid modeling operation would result in any parts with more than 20,000 triangles, they will be simplified to 20,000. If that cannot be done, usually in a case with thousands of non-overlapping components, the operation results in an error.

- There are methods to swap out the mesh data of an instance, making it easier to utilize the geometry of the operation while maintaining properties, attributes, tags, and children of the main part, such as [Attachments](../reference/engine/classes/Attachment.md), [Constraints](../reference/engine/classes/Constraint.md), [ParticleEmitters](../reference/engine/classes/ParticleEmitter.md), light objects, and decals. This approach also circumvents the potential "flicker" of completely replacing the original [PartOperation](../reference/engine/classes/PartOperation.md) with another.

  - If using this method with a [PartOperation](../reference/engine/classes/PartOperation.md) as the main part and none of the other parts are [MeshParts](../reference/engine/classes/MeshPart.md), you can substitute in the geometry of another [PartOperation](../reference/engine/classes/PartOperation.md) via [SubstituteGeometry()](../reference/engine/classes/PartOperation.md).
  - If the main part is a [MeshPart](../reference/engine/classes/MeshPart.md), you can use [MeshPart:ApplyMesh()](../reference/engine/classes/MeshPart.md).

- It's possible to call these methods on the client, but with some limitations. First, it must be done with objects **created** on the client. Secondly, there is no replication available from client to the server.

- The following properties from the main part are applied to the
resulting [PartOperations](../reference/engine/classes/PartOperation.md) or [MeshParts](../reference/engine/classes/MeshPart.md):

  - **Appearance** — [Color](../reference/engine/classes/BasePart.md), [BasePart.Material](../reference/engine/classes/BasePart.md), [BasePart.MaterialVariant](../reference/engine/classes/BasePart.md), [BasePart.Reflectance](../reference/engine/classes/BasePart.md),  [BasePart.Transparency](../reference/engine/classes/BasePart.md)
  - **Collision** — [BasePart.AudioCanCollide](../reference/engine/classes/BasePart.md), [BasePart.CanCollide](../reference/engine/classes/BasePart.md)
  - **Part** — [BasePart.Anchored](../reference/engine/classes/BasePart.md), [BasePart.CurrentPhysicalProperties](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29/%5BBasePart.CustomPhysicalProperties%5D%28../reference/engine/classes/BasePart)

### Colors and UVs

The colors of the resulting part(s) after solid modeling come from two places: the face colors and the part's [Color](../reference/engine/classes/BasePart.md).

- If the result is a [PartOperation](../reference/engine/classes/PartOperation.md), it will have the [Color](../reference/engine/classes/BasePart.md) of the first part you selected in Studio, but Studio uses the face colors by default to keep each face the same color as it was before the operation. You can enable its [UsePartColor](../reference/engine/classes/PartOperation.md) property in Studio to override this behavior and make the entire result a single color.
- If the result is a [MeshPart](../reference/engine/classes/MeshPart.md), its [Color](../reference/engine/classes/BasePart.md) will be white, and the face colors will always show through. You can adjust the tint of the resulting part(s) by changing their [Color](../reference/engine/classes/BasePart.md), but it will be mixed (multiplied) with the face colors. This tints the result rather than overriding the face colors completely. If you want complete control over the color of the output, it's best to make the inputs white first.

UVs are also handled differently depending of the type of result:

- [PartOperations](../reference/engine/classes/PartOperation.md) always have boxmapped UVs, which means each face will have the material/texture/decal from one direction (one of `-x`, `+x`, `-y`, `+y`, `-z`, `+z`) applied to it. This can stretch textures.
- [MeshParts](../reference/engine/classes/MeshPart.md) are not boxmapped. The UVs of the main part's mesh are used. Since Roblox does not currently have multi-material support, the UVs of faces originating from the other parts are given UVs of `(0, 0)`. For best results, ensure pixel `(0, 0)` of your texture has a reasonable color.

### Smoothing angle

A solid modeled part's [SmoothingAngle](../reference/engine/classes/PartOperation.md) property smooths angles between adjacent surfaces of the same color. A higher value produces a smoother appearance while a lower value produces a rougher appearance with more sharp edges.

While a value between 30 and 70 degrees usually produces a good result, values between 90 and 180 are not recommended as they may cause a "shadowing" effect on unions and intersections with sharp edges.

<GridContainer numColumns="2">
  

    [Upstream media: Solid modeled part with SmoothingAngle of 0](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/SmoothingAngle-0.png)
    
[SmoothingAngle](../reference/engine/classes/PartOperation.md) = `0`

  

  

    [Upstream media: Solid modeled part with SmoothingAngle of 45](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/solid-modeling/SmoothingAngle-45.png)
    
[SmoothingAngle](../reference/engine/classes/PartOperation.md) = `45`

  

</GridContainer>



You can only adjust a solid modeled part's [SmoothingAngle](../reference/engine/classes/PartOperation.md) property in Studio, and it isn't currently possible to adjust the smoothing angle of a [MeshPart](../reference/engine/classes/MeshPart.md).

Related: [Subject index](../../Indexes/parts.md) · [Reference home](../../INDEX.md)
