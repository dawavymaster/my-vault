---
title: Apply deformation — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/cage-meshes/apply-deformation.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/cage-meshes/apply-deformation.md
license: CC-BY-4.0 prose; MIT code samples
---

# Apply deformation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/cage-meshes/apply-deformation.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Once a target caged mesh and a layered caged mesh are imported into your experience, you can apply a deformation by parenting both [MeshParts](../../../reference/engine/classes/MeshPart.md) within a [Model](../../../reference/engine/classes/Model.md) and adding a [WeldConstraint](../../../reference/engine/classes/WeldConstraint.md).

[Upstream media: A grey twisted target, a red-and-white checker cube, and the checker cube reshaped to match the twisted target, in Studio.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Apply-Deformation-Hero.png)

## Deform a mesh

Download the reference files to follow along. The Blender project contains every shape, and each `.fbx` imports as a ready-made target or layered mesh with its cages.

<table>
<thead>
  <tr>
    <th><b>File</b></th>
    <th><b>Description</b></th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><a href="../../../assets/modeling/meshes/reference-files/Cage-Mesh-Examples.blend" download>Cage-Mesh-Examples.blend</a></td>
    <td>A Blender project containing every target and layered mesh in this guide, with their cages.</td>
  </tr>
  <tr>
    <td><a href="../../../assets/modeling/meshes/reference-files/Cube_Target.fbx" download>Cube_Target.fbx</a></td>
    <td>A cube target, ready to import as a [MeshPart](../../../reference/engine/classes/MeshPart.md) with a [WrapTarget](../../../reference/engine/classes/WrapTarget.md).</td>
  </tr>
  <tr>
    <td><a href="../../../assets/modeling/meshes/reference-files/Sphere_Target.fbx" download>Sphere_Target.fbx</a></td>
    <td>A sphere target, ready to import as a [MeshPart](../../../reference/engine/classes/MeshPart.md) with a [WrapTarget](../../../reference/engine/classes/WrapTarget.md).</td>
  </tr>
  <tr>
    <td><a href="../../../assets/modeling/meshes/reference-files/Cube-Flattened_Target.fbx" download>Cube-Flattened_Target.fbx</a></td>
    <td>A flattened cube target, ready to import as a [MeshPart](../../../reference/engine/classes/MeshPart.md) with a [WrapTarget](../../../reference/engine/classes/WrapTarget.md).</td>
  </tr>
  <tr>
    <td><a href="../../../assets/modeling/meshes/reference-files/Layered-Mesh1.fbx" download>Layered-Mesh1.fbx</a></td>
    <td>A layered mesh with inner and outer cages, ready to import as a [MeshPart](../../../reference/engine/classes/MeshPart.md) with a [WrapLayer](../../../reference/engine/classes/WrapLayer.md).</td>
  </tr>
  <tr>
    <td><a href="../../../assets/modeling/meshes/reference-files/Layered-Mesh2.fbx" download>Layered-Mesh2.fbx</a></td>
    <td>A second layered mesh, ready to import as a [MeshPart](../../../reference/engine/classes/MeshPart.md) with a [WrapLayer](../../../reference/engine/classes/WrapLayer.md).</td>
  </tr>
</tbody>
</table>

1. Ensure that your workspace includes two 3D objects: a target [MeshPart](../../../reference/engine/classes/MeshPart.md) and a layered [MeshPart](../../../reference/engine/classes/MeshPart.md).
   1. Confirm the target has a [WrapTarget](../../../reference/engine/classes/WrapTarget.md) and the deforming mesh has a [WrapLayer](../../../reference/engine/classes/WrapLayer.md).

      <GridContainer numColumns="2">
        

          [Upstream media: The Studio Explorer showing the target MeshPart with a child WrapTarget object.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/WrapTarget-Explorer.png)
          
Target: a [WrapTarget](../../../reference/engine/classes/WrapTarget.md)

        

        

          [Upstream media: The Studio Explorer showing the layered MeshPart with a child WrapLayer object.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/WrapLayer-Explorer.png)
          
Deforming mesh: a [WrapLayer](../../../reference/engine/classes/WrapLayer.md)

        

      </GridContainer>

   2. (Optional) If testing or applying multiple deformations, make a copy of your layered mesh to ensure you have an original copy later.

2. In the Explorer, parent both target and layered [MeshParts](../../../reference/engine/classes/MeshPart.md) in one [Model](../../../reference/engine/classes/Model.md).

   [Upstream media: The Studio Explorer showing the target and layered MeshParts grouped in one Model.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Group-And-Align.png)

3. Add a [WeldConstraint](../../../reference/engine/classes/WeldConstraint.md) to the layered [MeshPart](../../../reference/engine/classes/MeshPart.md), then:
   1. Set `Part0` to the layered mesh.
   2. Set `Part1` to the target mesh.

   [Upstream media: The WeldConstraint properties with Part0 set to the layered mesh and Part1 set to the target.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/WeldConstraint-First-Layer.png)

4. In the Properties window, change [WrapLayer.Order](../../../reference/engine/classes/WrapLayer.md) from the default value to another number, such as `2` or `5`.
   1. Changing this property triggers the deformation in the 3D workspace so the layered mesh reshapes to match the shape of the target.
   2. If the order is incorrect with other layers, such as a T-shirt wrapping over a sweater, you can change this property at any time.

   [Upstream media: The WrapLayer properties with the Order property set.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/WrapLayer-Order-Property.png)

5. (Optional) The deformation is retained after it computes, so you can delete the duplicated layered mesh and the [WeldConstraint](../../../reference/engine/classes/WeldConstraint.md) and reset [WrapLayer.Order](../../../reference/engine/classes/WrapLayer.md), leaving a single deformed mesh. This is useful to simplify your workspace when applying multiple deformations.

   [Upstream media: A grey cube target beside the checker layered mesh deformed onto it, in Studio.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Basic-Deformation.png)

6. Experiment further. Try deforming the reference layered meshes onto the other target shapes, or [deform multiple meshes onto a single target](#deform-multiple-meshes-to-a-single-target).

## Deform multiple meshes to a single target

You can continue to add layered meshes to a target by repeating the process of adding a layered mesh and a weld. Every time a layered mesh is added to a target, Roblox recalculates the surface of the mesh, allowing you to continually add to your target mesh.



Every mesh you layer onto a target must share the same UV layout as the target. Roblox pairs each layer to the target by UV, so mismatched UVs won't deform correctly.



1. With your existing deformed mesh in the workspace, add a new layered [MeshPart](../../../reference/engine/classes/MeshPart.md) into your [Model](../../../reference/engine/classes/Model.md).

   [Upstream media: The Studio Explorer showing a second layered MeshPart added to the Model alongside the first.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Add-Second-WrapLayer.png)

2. Add a [WeldConstraint](../../../reference/engine/classes/WeldConstraint.md) to the new layered [MeshPart](../../../reference/engine/classes/MeshPart.md), then:
   1. Set `Part0` to the original layered mesh.
   2. Set `Part1` to the new layered mesh.

   [Upstream media: The WeldConstraint properties with Part0 set to the first layered mesh and Part1 set to the second.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/WeldConstraint-Second-Layer.png)

3. Change [WrapLayer.Order](../../../reference/engine/classes/WrapLayer.md) in the Properties window. Changing this property triggers the deformation, and the mesh reshapes to match the target. Each layer's [WrapLayer.Order](../../../reference/engine/classes/WrapLayer.md) determines which one renders on top.

   <GridContainer numColumns="2">
     

       [Upstream media: The second layer rendering on top of the first in Studio.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Ordering-Example-1.png)
       
The first layer's [WrapLayer.Order](../../../reference/engine/classes/WrapLayer.md) is `1` and the second layer's is `2`, so the second layer renders on top.

     

     

       [Upstream media: The first layer rendering on top of the second in Studio.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Ordering-Example-2.png)
       
Updating the first layer's [WrapLayer.Order](../../../reference/engine/classes/WrapLayer.md) to `2`, and setting the second layer to `1`, brings the first layer on top.

     

   </GridContainer>

## Deform an accessory on an avatar

All Roblox avatars share the same standard body cage. Because cages pair by UV, an accessory caged to that shared layout fits every avatar body. Note that the example meshes in this guide use their own cages, so they aren't compatible with Roblox's standard body cage.

<GridContainer numColumns="2">
  
[Upstream media: Head and upper-torso cage meshes shown as wireframes on an avatar.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Cage-Mesh-Visual.png)  
Head and Upper Torso cage mesh objects (wireframe)



  
[Upstream media: The Explorer showing cage objects on each of the 15 avatar body parts.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Cage-Mesh-Data-Model.png)
Cage objects must exist for each of the 15 body parts


</GridContainer>

When creating avatar characters and avatar accessories, a similar process of layering applies to a [Humanoid](../../../reference/engine/classes/Humanoid.md) character's body cages, and the layered accessory pipeline composes the layered mesh automatically. This allows fitting across body types and transferring skinning data through [WrapLayer.AutoSkin](../../../reference/engine/classes/WrapLayer.md).



If you are creating your own custom non-Marketplace characters that utilize a unique cage / UV solution, see [Layered accessories on non-R15](../../../characters/appearance.md#layered-accessories-on-non-r15).



For an overview of creating your first layered accessory, see the following video:





For the full avatar workflow, see [Layered accessories](../../../avatar/layered-accessories/index.md), the [Accessory Fitting Tool](../../../avatar/accessory-fitting-tool.md), and [Automatic Skinning Transfer](../../../avatar/automatic-skinning-transfer.md).

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
