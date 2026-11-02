---
title: Assemblies — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/assemblies.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/assemblies.md
license: CC-BY-4.0 prose; MIT code samples
---

# Assemblies

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/assemblies.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

An **assembly** is one or more [parts](../parts/index.md) welded by a rigid [WeldConstraint](../reference/engine/classes/WeldConstraint.md) or connected through movable joints, like [Motor6Ds](../reference/engine/classes/Motor6D.md). You can group an assembly of parts in a [model](../parts/models.md) container to quickly organize the parts and related objects as a single asset.



  

    [Upstream media: A light blue cube against a dark blue background that represents an assembly of 1 part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Example-Block.png)
    
1&nbsp;assembly; 1&nbsp;part

  

  

    [Upstream media: A humanoid character model against a dark blue background that represents an assembly of 18 parts.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Example-Avatar.png)
    
1&nbsp;assembly; 18&nbsp;parts

  

  

    [Upstream media: A pirate that represents an assemble of 179 parts.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Example-Ship.png)
    
1&nbsp;assembly; 179&nbsp;parts

  






From a physics perspective, an assembly is considered a single **rigid&nbsp;body**, meaning no force can push or pull the connected parts from each other, and they will move as a single unit. All forces applied to a specific [BasePart](../reference/engine/classes/BasePart.md) are applied to its assembly&nbsp;&mdash; for instance, [BasePart:ApplyImpulse()](../reference/engine/classes/BasePart.md) applies impulse to the assembly at [BasePart.AssemblyCenterOfMass](../reference/engine/classes/BasePart.md).



The joints that combine multiple parts into assemblies are only active in the [Workspace](../reference/engine/classes/Workspace.md) or another [WorldModel](../reference/engine/classes/WorldModel.md) instance. If the parts are stored elsewhere, all of the welds/connections that combine parts into assemblies will be non-functional.





To view colored outlines around parts in order to visualize single rigid body assemblies, toggle on **Assemblies** from the [Visualization&nbsp;Options](../studio/ui-overview.md#visualization-options) widget in the upper‑right corner of the 3D viewport.



## Assembly properties

The following [BasePart](../reference/engine/classes/BasePart.md) properties show data regarding its assembly. Their values will be the same for any part in the same assembly, so it doesn't matter which part you use.

<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[BasePart.AssemblyLinearVelocity](../reference/engine/classes/BasePart.md)</td>
		<td>The linear velocity vector of the part's assembly. Setting the velocity directly may lead to unrealistic motion, so usage of a [VectorForce](../reference/engine/classes/VectorForce.md) or [LinearVelocity](../reference/engine/classes/LinearVelocity.md) constraint is preferred, or [BasePart:ApplyImpulse()](../reference/engine/classes/BasePart.md) for an instantaneous change in linear velocity.</td>
	</tr>
	<tr>
		<td>[BasePart.AssemblyAngularVelocity](../reference/engine/classes/BasePart.md)</td>
		<td>The angular velocity vector of the part's assembly. Setting the velocity directly may lead to unrealistic motion, so usage of a [Torque](../reference/engine/classes/Torque.md) or [AngularVelocity](../reference/engine/classes/AngularVelocity.md) constraint is preferred, or [BasePart:ApplyAngularImpulse()](../reference/engine/classes/BasePart.md) for an instantaneous change in angular velocity.</td>
	</tr>
	<tr>
		<td>[BasePart.AssemblyCenterOfMass](../reference/engine/classes/BasePart.md)</td>
		<td>A read-only position calculated via the mass and position of all the parts in the assembly. A force applied to the center of mass will not cause angular acceleration, only linear.</td>
	</tr>
	<tr>
		<td>[BasePart.AssemblyMass](../reference/engine/classes/BasePart.md)</td>
		<td>The sum of the [BasePart.Mass](../reference/engine/classes/BasePart.md) of all parts in the assembly. If the assembly has an anchored part, the assembly's mass is considered infinite.</td>
	</tr>
	<tr>
		<td>[BasePart.AssemblyRootPart](../reference/engine/classes/BasePart.md)</td>
		<td>The part automatically chosen to represent the assembly's [root&nbsp;part](#assembly-root-part).</td>
	</tr>
</tbody>
</table>

## Assembly root part

Every assembly has a **root&nbsp;part** indicated by its [AssemblyRootPart](../reference/engine/classes/BasePart.md) property. This is the part that doesn't move when [Motor6D](../reference/engine/classes/Motor6D.md) transforms are updated, as well as the part used to keep consistent physics replication and network ownership.

You cannot explicitly set the root part, but the following factors affect probability from highest to lowest:



	
[Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Arrow-Higher.png)

	

	An [Anchored](../reference/engine/classes/BasePart.md) part will always be assigned as the root part.
	





	
[Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Arrow-High.png)

	

	Parts with [Massless](../reference/engine/classes/BasePart.md) set to **false** (default) take precedence.
	





	
[Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Arrow-Low.png)

	

	Higher [RootPriority](../reference/engine/classes/BasePart.md) values take precedence.
	





	
[Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Arrow-Lower.png)

	

	Precedence based on the part's size (largest face area), with multipliers for specific part types. [Seats](../reference/engine/classes/Seat.md) and [VehicleSeats](../reference/engine/classes/VehicleSeat.md) receive the highest multiplier, followed by parts named **HumanoidRootPart**, then parts named **Torso**.
	




## Anchoring behavior

When one of an assembly's parts is anchored, that part becomes the root part and all of the other parts become implicitly anchored with it. The following sequence illustrates this behavior.

1. Below, four parts are welded together with [WeldConstraints](../reference/engine/classes/WeldConstraint.md) (green&nbsp;bars) to form a single assembly, as indicated by the matching colored outlines.

   

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Anchor-Diagram-1.png)
     
Four parts welded to become a single assembly

   


2. If just **one** part in the assembly is anchored, the assembly will not change, other than the root part potentially changing (the&nbsp;anchored part always has the highest [priority](#assembly-root-part) for becoming the root&nbsp;part).

   

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Anchor-Diagram-2.png)
     
Anchored part (as indicated with an anchor icon) becomes the new root part

   


3. If more than one part is anchored, the assembly will **split**. Below, both the left and top parts are anchored, so the original assembly splits into two assemblies as shown by the colored outlines. Also, the [WeldConstraint](../reference/engine/classes/WeldConstraint.md) between the two assemblies deactivates, since you cannot have an active weld between two anchored assemblies.

   

     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/assemblies/Assembly-Anchor-Diagram-3.png)
     
Two assemblies with anchored parts as their respective root parts

   


   

   If you want to anchor all parts in an assembly, you only need to anchor the assembly's root part. Anchoring all parts is actually less performant, as it creates more assemblies.

Related: [Subject index](../../Indexes/physics.md) · [Reference home](../../INDEX.md)
