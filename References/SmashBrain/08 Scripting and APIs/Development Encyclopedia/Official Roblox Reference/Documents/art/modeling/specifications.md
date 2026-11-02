---
title: General specifications — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/specifications.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/specifications.md
license: CC-BY-4.0 prose; MIT code samples
---

# General specifications

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/specifications.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Roblox supports a wide variety of mesh configurations created from third-party software such as [Blender](https://www.blender.org) or [Maya](https://www.autodesk.com/products/maya/overview).

Check that your model meets the following modeling specifications and guidelines before exporting to ensure Studio compatibility. Specific types of assets, like characters and accessories, have additional specifications:



<AlertTitle>If creating other types of 3D models:</AlertTitle>
<ul>
<li>For rigid accessories, see [accessory specifications](../../avatar/rigid-accessories/specifications.md) and [accessory export settings](../../avatar/rigid-accessories/export.md).</li> 

<li>For layered accessories, see [layered accessory specifications](../../avatar/layered-accessories/specifications.md) and [layered export settings](../../avatar/layered-accessories/export.md).</li> 

<li>For avatar characters, see [avatar specifications](../../avatar/character-bodies/specifications.md) and [avatar export settings](../../avatar/character-bodies/export.md).</li>
</ul>



When ready to export, see the [export settings](export-requirements.md) for mesh export settings for Blender and Maya.



If you meet certain account requirements, you can sell your custom meshes as accessories on the Marketplace. See [Rigid accessories](../../avatar/rigid-accessories/index.md) for an overview on the creation process for these types of accessories.



## Geometry

See the following specifications for general geometry:

- **Budgets** - Individual meshes can not exceed 20,000 triangles. Avatar items have their own individual budget requirements for [character bodies](../../avatar/character-bodies/specifications.md), [rigid accessories](../../avatar/rigid-accessories/specifications.md), and [layered accessories](../../avatar/layered-accessories/specifications.md).
- **Watertight** - All geometry must be watertight without exposed holes or backfaces.
- **No N-gons** - Meshes must be in quads where possible.
- **Volume** - Meshes cannot be 0 thickness and must have some volume.

## Rigging and skinning

Roblox supports third-party meshes with an internal rig, or skeleton structure that can be used as additional articulation points in your model. For more information on the specific standards for R15 rigs, see [Character body specifications - Rigging](../../avatar/character-bodies/specifications.md#rigging).

<GridContainer numColumns="2">
  

    [Upstream media: A cartoon-ish low polygon model of a puffer fish.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/importing-custom-3d-rigs/Rig-Custom-Puffer-Blender.png)
    
Generic rig model.

  

  

    [Upstream media: The Outliner in Blender of the puffer fish model, showing the armature bone structure.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/importing-custom-3d-rigs/Rig-Hierarchy-Custom-Blender-Bones.png)
    
Generic rig bone structure (Blender).

  

</GridContainer>

See the following requirements for general rigging and skinning:

- **Transformations** - All bones (Blender) or joints (Maya) must be frozen and have scale values set to `1`, `1`, `1` and rotation values set to `0`, `0`, `0`.
- **Symmetry** - When possible, maintain symmetry when applying influences to a rig
- **Root joint** - The root bone or joint should always be set to `0`, `0`, `0`.
- **Max influences** - A vertex can not be influenced by more than 4 bones or joints.
- **No Root influences** - Do not apply influences to the Root bone or joint.

## Textures

- Roblox supports basic color textures and modern [PBR textures](surface-appearance.md).
- For instructions on assigning texture images to natively import with your mesh, see [Assign textures in modeling tools](assign-textures.md).
- For technical requirements and best practices when generating individual texture images, see [Texture specifications](texture-specifications.md).

## Animations

An animation can be included on any `.fbx` mesh export. For information on prepping a character animation from a modeling software for export, see [Export animations from Maya](../characters/export-avatar-animations-from-maya.md).

See the following requirements for assets with animation:

- **Single track animation** - Only a single animation track can be exported with a mesh or model. If you want to export multiple animations, you need to create separate exports for each animation you want to import.

## Inner and outer cages

Inner and Outer cages are non-rendered meshes that Roblox uses to define the inner and outer surfaces of a mesh using a [WrapLayer](../../reference/engine/classes/WrapLayer.md) or [WrapTarget](../../reference/engine/classes/WrapTarget.md) instance. These cages are most often used with characters and accessories, though you can use cage meshes for any mesh object.



Character models must include an outer cage in order to properly equip layered accessories. For more information, see [Character body specifications](../../avatar/character-bodies/specifications.md).



For general use, see the following requirements for adding inner and outer cage meshes to your model:

- **Naming conventions** - The inner and outer cage must be named after the primary mesh object with **\_InnerCage** and **\_OuterCage** affixed.

   [Upstream media: The Outliner in Blender showing two mesh objects called Tshirt_InnerCage and Tshirt_OuterCage.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/accessories/lc-blender-selecting-cage-in-outlier.png)

- **Outer cage** - Models, such as a playable character, that aren't expected to deform but are the target of meshes that will stretch over it, only require an outer cage.
  - For more information on applying and implementing cages on non-Humanoid targets, see [layered accessories on non-R15](../../characters/appearance.md#layered-accessories-on-non-r15).
- **Vertices and UV map** - Don't delete vertices or alter the UVs on the Inner or Outer Cages as this can cause errors when importing in Studio or when equipping onto a character.
- **Symmetry and consistency** - Keep each face (the space between vertices) consistently sized and retain symmetry wherever possible. Use symmetry tools in your modeling software whenever possible.

Related: [Subject index](../../../Indexes/art.md) · [Reference home](../../../INDEX.md)
