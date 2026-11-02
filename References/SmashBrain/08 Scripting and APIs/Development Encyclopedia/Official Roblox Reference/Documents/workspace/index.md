---
title: 3D workspace — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: workspace/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# 3D workspace

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

[Workspace](../reference/engine/classes/Workspace.md) is a container service that holds objects that you want the
Roblox Engine to render in the 3D world. You typically will add these objects to
the workspace:

- [BasePart](../reference/engine/classes/BasePart.md) objects, which includes both [Part](../reference/engine/classes/Part.md) and [MeshPart](../reference/engine/classes/MeshPart.md) objects.
- [Attachment](../reference/engine/classes/Attachment.md) objects, which you can attach to special effect generators like a [ParticleEmitter](../reference/engine/classes/ParticleEmitter.md), UI objects like a [BillboardGui](../reference/engine/classes/BillboardGui.md), physical [Constraints](../reference/engine/classes/Constraint.md), and more.
- [Model](../reference/engine/classes/Model.md) objects that organize geometric groupings.
- [Script](../reference/engine/classes/Script.md) objects that are parented by other objects in the workspace.
  Scripts aren't rendered but can affect another object's rendering.

## Parts

[Part](../reference/engine/classes/Part.md) objects represent the primitive building blocks in Roblox. By default, all parts have their physics simulated and are rendered if they appear in the 3D workspace. Parts can take the shape of blocks, spheres, cylinders, wedges, or corner wedges. In addition, [TrussPart](../reference/engine/classes/TrussPart.md) acts as a truss beam that characters can climb like a ladder.





	

	[Upstream media: A single Block part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Block.png)
	
<center>Block</center>

	





	

	[Upstream media: A single Sphere part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Sphere.png)
	
<center>Sphere</center>

	





	

	[Upstream media: A single Cylinder part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Cylinder.png)
	
<center>Cylinder</center>

	





	

	[Upstream media: A single Wedge part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Wedge.png)
	
<center>Wedge</center>

	





	

	[Upstream media: A single Corner Wedge part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Corner-Wedge.png)
	
<center>Corner Wedge</center>

	






You can also apply [solid modeling](../parts/solid-modeling.md) operations to parts, such as union or negate, to combine them into something more complex like bowls or hollow pipes.

## Meshes

A [MeshPart](../reference/engine/classes/MeshPart.md) is an object that represents a mesh (a collection of
vertices, edges, and faces that make up a 3D object). You typically create
meshes using third-party software such as [Blender](https://www.blender.org) or [Maya](https://www.autodesk.com/products/maya/overview),
then import them as a [MeshPart](../reference/engine/classes/MeshPart.md) using Studio.

Meshes can include far more detail than any solid modeling you can do in
Studio. They can also have internal rigs and textures, allowing you to
create lifelike objects that you can pose and animate.

<GridContainer numColumns="2">
  

    [Upstream media: A high-quality treasure chest mesh with a texture.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Mesh-Textured.jpg)
    
Mesh with texture

  

  

    [Upstream media: A realistic looking leafy bush with shadows and depth.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Mesh-SurfaceAppearance.jpg)
    
Mesh with SurfaceAppearance

  

</GridContainer>

## Terrain

The [Terrain](../reference/engine/classes/Terrain.md) object allows you to generate and sculpt detailed and realistic terrain environments, such as mountains, bodies of water, grass-covered hills, or a flat desert. Using the [Terrain Editor](../studio/terrain-editor.md), you can easily generate and alter large regions of terrain.

[Upstream media: A viewport view of desert terrain with mountains in the distance.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/terrain/Showcase.jpg)

## Models

A [Model](../reference/engine/classes/Model.md) is a container object for **geometric groupings**, such as
[BasePart](../reference/engine/classes/BasePart.md), [Motor6D](../reference/engine/classes/Motor6D.md) objects, and other models. Models can be simple
groupings or you can set a primary part within the model, so that it functions as
an assembly, which the physics engine treats as a single rigid body. Models can
also contain scripts that act on the individual objects of the model.

<GridContainer numColumns="2">
	

		[Upstream media: A humanoid model of a creepy girl with four red eyes standing in an A pose. She wears a maroon dress with webs and bright red stockings.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/model-objects/Model-Example-3D.jpg)
		
A model named Octavia

	

	

    	[Upstream media: A close up view of the model](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/model-objects/Model-Example-Hierarchy.png)
    	
The groupings that comprise the model

    

</GridContainer>

## Workspace access in scripts

Within a script, you can access a place's [Workspace](../reference/engine/classes/Workspace.md) in three different ways, all of which are valid.

- `game:GetService("Workspace")`
- `workspace`
- `game.Workspace`

From there, you can carry out a large set of use cases to script logic for your
games and create dynamic worlds and interactions. For example:

- Obtain a reference to any object in the workspace to change its properties during runtime.
- Obtain a reference to a user's [Camera](../reference/engine/classes/Camera.md) object to [manipulate their view](camera/index.md) of the workspace.
- Listen for events on objects in the workspace to carry out
  logic at specific times, such as when a user's playable character [touches an object](collisions.md).

Related: [Subject index](../../Indexes/workspace.md) · [Reference home](../../INDEX.md)
