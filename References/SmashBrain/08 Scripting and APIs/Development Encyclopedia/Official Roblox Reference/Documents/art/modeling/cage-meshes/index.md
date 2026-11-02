---
title: Cage meshes — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/cage-meshes/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/cage-meshes/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Cage meshes

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/cage-meshes/index.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Cage meshes** are invisible surfaces of a [MeshPart](../../../reference/engine/classes/MeshPart.md) that allow other supported meshes to stretch and deform over each other. With cage meshes, you can create a set of meshes that can dynamically resize, reshape, and layer over another mesh of any shape or size.

They power **layered accessories** — 3D accessories such as jackets, dresses, and cardigans that stretch to fit a character body and stack naturally on top of one another — and you can also apply them to any [MeshPart](../../../reference/engine/classes/MeshPart.md), as long as all the cage meshes [share the same UV mapping](#how-cages-pair).





### Reshape volume




  [Upstream media: A mesh](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Outer-Cage-Hero.png)
  
An outer cage is an invisible surface that can reshape a mesh's volume.







### Deform any shape




  [Upstream media: A single source cube asset deformed onto several different target shapes — a diamond, a sphere, a cube, and twisted shapes — in Studio.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Cage-Intro-Hero.png)
  
A single caged mesh deformed onto many differently-shaped targets.







### Layered accessories




  [Upstream media: An avatar wearing a layered red coat over a camo shirt, shown fitting across different body shapes.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Layered-Accessory-Hero.png)
  
Layered accessories stretch and stack to fit different avatar body shapes.








A cage mesh is a simplified copy of a render mesh that defines a wrapping surface. Unlike Roblox's [collision system](../../../workspace/collisions.md), which works universally, cage meshes can only work with other paired cage meshes.

To fit one mesh over another, Roblox pairs the vertices of one cage with those of the other by their UV coordinates, then reshapes the render mesh so that its cage matches the target cage. Cage meshes are typically configured in a modeling tool such as [Blender](https://www.blender.org) or [Maya](https://www.autodesk.com/products/maya/overview).



In specific cases, you can also create and reshape cage meshes programmatically at runtime, such as in experiences that let users build and customize avatar items. See [Avatar in-experience creation](../../../avatar/in-experience-creation.md).



## Cage mesh components

In Studio, cage meshes are children of a [MeshPart](../../../reference/engine/classes/MeshPart.md) and are represented by descendants of the [BaseWrap](../../../reference/engine/classes/BaseWrap.md) class:

<table>
<thead>
  <tr>
    <th width="34%">Cage mesh type</th>
    <th width="33%">In Blender</th>
    <th width="33%">In Studio</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>
      [WrapTarget](../../../reference/engine/classes/WrapTarget.md)


      The initial caged surface that other paired cage meshes can target. 

Every caging deformation requires a target mesh.
    </td>
    <td>
      [Upstream media: The Blender Outliner showing a render mesh with a single _OuterCage.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Blender-Outliner-Target.png)

      A render mesh with a single `_OuterCage` mesh.
    </td>
    <td>
      [Upstream media: The Studio Explorer showing a MeshPart with a child WrapTarget object.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/WrapTarget-Explorer.png)

      A [MeshPart](../../../reference/engine/classes/MeshPart.md) with a child [WrapTarget](../../../reference/engine/classes/WrapTarget.md).
    </td>
  </tr>
  <tr>
    <td>
      [WrapLayer](../../../reference/engine/classes/WrapLayer.md)


      Allows its parent [MeshPart](../../../reference/engine/classes/MeshPart.md) to wrap around a [WrapTarget](../../../reference/engine/classes/WrapTarget.md), such as a layered clothing accessory wrapping over an avatar body.

 All targets and layers must share identical UVs.
    </td>
    <td>
      [Upstream media: The Blender Outliner showing a render mesh with an _InnerCage and an _OuterCage.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Blender-Outliner-Layer.png)

      A render mesh with an `_InnerCage` and an `_OuterCage` mesh.
    </td>
    <td>
      [Upstream media: The Studio Explorer showing a MeshPart with a child WrapLayer object.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/WrapLayer-Explorer.png)

      A [MeshPart](../../../reference/engine/classes/MeshPart.md) with a child [WrapLayer](../../../reference/engine/classes/WrapLayer.md).
    </td>
  </tr>
</tbody>
</table>

Because a cage behaves like a component of its parent, a [MeshPart](../../../reference/engine/classes/MeshPart.md) is the only valid parent for these objects. You author cage meshes alongside your render mesh in a modeling application like [Blender](https://www.blender.org) or [Maya](https://www.autodesk.com/products/maya/overview) and import them together.



When you import a model that contains cage meshes, make sure **Uses Cages** is enabled in the [3D Importer](../../../studio/importer.md#import-settings) so that Studio detects the cages and creates the cage objects for you.



## How cages pair

Roblox pairs cages by their **UV coordinates** rather than by position, so any two cages that share a UV layout can wrap over each other, even when their shapes differ. This is what lets a single accessory fit bodies of completely different shapes and sizes without remodeling it for each one.

[Upstream media: A shared UV layout in the Blender UV editor, laid out as an unwrapped cube cross.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/UV-Map.png)

The following shapes are completely different, but they all share the identical UV map above, so a single layered mesh can deform onto any of them.

<GridContainer numColumns="3">
  

    [Upstream media: A cube in the Blender viewport.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Cube-shape.png)
    
Cube

  

  

    [Upstream media: A sphere in the Blender viewport.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Sphere-shape.png)
    
Sphere — shaped from a cube

  

  

    [Upstream media: A flattened, twisted shape in the Blender viewport.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/cage-meshes/Flatten-Shape.png)
    
Flattened — sculpted from a cube

  

</GridContainer>

## Create caged assets

Use the following guides to create caged assets. Each guide includes downloadable files and basic implementation steps to follow along.

- [Create cages in Blender](create-cages.md) — author the outer and inner cages for a model and import them into Studio.
- [Apply deformation](apply-deformation.md) — deform a caged mesh onto a target with a [WrapLayer](../../../reference/engine/classes/WrapLayer.md).
- [Create your own layered accessory](../../accessories/creating/index.md) — create a layered accessory using Roblox's provided reference cages.

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
