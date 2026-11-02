---
title: Custom 3D assets — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Custom 3D assets

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Meshes are **custom 3D assets** that let you personalize and stylize your game's environment and characters. Unlike parts, which you can directly create in Studio, you need to use a third-party modeling application like [Blender](https://www.blender.org) or [Maya](https://www.autodesk.com/products/maya/overview) to design and model meshes, then import them into Studio. Studio represents imported meshes as [MeshPart](../../reference/engine/classes/MeshPart.md) objects, descendants of the [BasePart](../../reference/engine/classes/BasePart.md) class.



Many 3D assets are made up of several meshes that are parented to a single [Model](../../reference/engine/classes/Model.md) object.



Meshes typically fall into one of three types of application in games:

- Meshes for **decorating your game's environment**, such as plants, buildings, and vehicles.
- Meshes for **individual body parts** for avatars or non-player characters (NPCs).
- Meshes for **cosmetic accessories** that characters can equip and wear, such as clothing, props, and weapons.

Each mesh type must meet specifications according to how you are going to use the mesh on the platform. For example, while all meshes must meet general mesh specifications, meshes for characters must also meet character specifications that account for rigging and skinning data. For a full list of specifications for different types of meshes, see [Resources](#resources).

In addition, if you meet certain account requirements, you can publish and sell collections of meshes that are parented to a single [Model](../../reference/engine/classes/Model.md) object. For example, you can publish avatar-ready models on the Marketplace and earn a commission for each sale, or you can sell models on the Creator Store and earn 100% of net proceeds on each transaction.



For more information on monetizing meshes, see [Monetize avatar items](https://create.roblox.com/docs/monetize-avatar) and [Creator Store - Distribute and sell assets](../../production/creator-store.md#distribute-and-sell-assets).



<GridContainer numColumns="3">
  

    [Upstream media: A cluttered interior room with a candle in the forefront and spooky interior lighting from the Mystery of Duvall Drive game](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Mystery-of-Duvall-Example.png)
    
Use custom meshes and models to give your environments ambiance and depth

  

  

    [Upstream media: A floating alien creature in space, from the Beyond The Dark game](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Beyond-The-Dark-Example.png)
    
Design a custom character unique to your game

  

  

    [Upstream media: A Roblox avatar wearing a glossy puffy jacket and jeans](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/Layered-Clothing-Example.png)
    
Create custom accessories, clothing, and characters that anyone can wear and use

  

</GridContainer>

## Supported 3D assets

Roblox supports many types of custom 3D assets, as long as they adhere to the [general mesh specifications](specifications.md). A basic custom 3D asset consists of at least one [MeshPart](../../reference/engine/classes/MeshPart.md) object and one texture:

<GridContainer numColumns="3">
  

    [Upstream media: A plain white tree mesh without a texture](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Basic-Mesh-Example.png)
    
A [MeshPart](../../reference/engine/classes/MeshPart.md) object sets the shape and geometry of the 3D asset

  

  

    [Upstream media: Various color maps used to apply textures to the tree bark, and inner, middle, and outer leaves](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Basic-Texture-Example.png)
    
A texture image map applies a surface appearance and color

  

  

    [Upstream media: The tree mesh and the image maps combined to create a single tree](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Basic-Mesh-Combined-Example.png)
    
The mesh and texture combine to make a unique custom 3D asset

  

</GridContainer>

Studio also supports custom 3D assets that include [rigging and skinning](#rigging-and-skinning) data, [PBR textures](#pbr-textures), and other [Studio-related objects](#studio-related-objects) like cage meshes and attachments. Many of these various components are required if you are creating avatar character models or accessories.

### Rigging and skinning

A **rigged mesh** is a [MeshPart](../../reference/engine/classes/MeshPart.md) object with an internal poseable skeleton rig and bone structure. Rigged meshes allow mesh surfaces to rotate and move where internal bone joints are placed within a model, such as a character's knee or elbow. Skinning a rigged mesh allows the mesh to bend organically, imitating the natural way joints would move in real life.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Head-Rigid-Example.mp4)

    
Without skinning, the entire head mesh rotates on a single axis

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Head-Skinned-Example.mp4)

    
With skinning, the head mesh bends naturally at the neck, and the bottom of the neck stays connected to the torso

  

</GridContainer>

For more information on rigging and skinning, see [Rigging and skinning](rigging.md).

### PBR textures

**Physically-Based rendering** (PBR) textures allow you to represent realistic shading and lighting by using multiple types of texture images, or **maps**, on a single 3D asset. Combining multiple texture maps can more accurately simulate color, roughness, and reflectivity in any lighting environment, and can enhance the visual elements of your assets and environment.

<GridContainer numColumns="2">
  [Upstream media: A realistic looking leafy bush with shadows and depth.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-Example-1.jpg)
  [Upstream media: A realistic looking rock with moss on the top.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-Example-3.jpg)
</GridContainer>

For more information on PBR textures, see [PBR textures](surface-appearance.md).

### Studio-related objects

Studio automatically converts certain types of objects found in 3D modeling files as specific workspace objects in the game. These are typically used when creating a character or accessory, and configuring these in your modeling software can sometimes be the primary way of correctly setting up these Studio objects.

The following objects are automatically created in Studio if they are detected by the 3D Importer:

- [Attachment](../../reference/engine/classes/Attachment.md) - Created when Studio detects mesh objects that include `_Att` at the end of their name.
- [WrapTarget](../../reference/engine/classes/WrapTarget.md) - Created when Studio detects mesh objects that include `_OuterCage` at the end of their name.
- [WrapLayer](../../reference/engine/classes/WrapLayer.md) - Created when Studio detects a mesh object with `_InnerCage` and similarly named mesh object with `_OuterCage` at the end of their names.
- [FaceControls](../../reference/engine/classes/FaceControls.md) - Created when Studio detects an avatar character head and the appropriate facial animation data in the model.

For more information on how the [WrapTarget](../../reference/engine/classes/WrapTarget.md) and [WrapLayer](../../reference/engine/classes/WrapLayer.md) objects reshape and layer meshes, see [Cage meshes](cage-meshes/index.md).

## Resources

There are a variety of resources available for creators of all backgrounds to get started with custom 3D assets.

If you are interested in specific avatar creation topics, use the following table to find guides and resources that best match your needs:

<table>
<thead>
  <tr>
    <th>Topic</th>
    <th>Resources</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Reference files</td>
    <td>[Example models, project kits, and templates](project-files.md)</td>
  </tr>
  <tr>
    <td>Technical specs</td>
    <td>[.FBX export settings](export-requirements.md)

[General mesh specifications](specifications.md)


    [Avatar specifications](../../avatar/character-bodies/specifications.md)

[Accessory specifications](../../avatar/rigid-accessories/index.md)

[Marketplace policy](../../marketplace/marketplace-policy.md)</td>
  </tr>
  <tr>
    <td>Bodies and clothing creation</td>
    <td>[Accessories overview](../../avatar/rigid-accessories/index.md)

[Bodies overview](../../avatar/character-bodies/index.md)

[Face accessory creation](../characters/facial-animation/create-face-accessories.md)

[Accessory Fitting Tool](../../avatar/accessory-fitting-tool.md)

[Accessory specifications](../../avatar/rigid-accessories/specifications.md)

[Marketplace requirements](../../marketplace/marketplace-policy.md)</td>
  </tr>
  <tr>
    <td>Texturing</td>
    <td>[Texture specifications](texture-specifications.md)

[PBR textures](surface-appearance.md)</td>
  </tr>
  <tr>
    <td>Rigging and skinning</td>
    <td>[Rigging and skinning overview](rigging.md)

[Basic mesh rigging](rig-a-simple-mesh.md) 

[Facial bone rigging](../characters/facial-animation/create-basic-heads.md#rig-and-skin-the-head)

[Facial bone skinning](../characters/facial-animation/create-basic-heads.md#skin-joints)

[Avatar rigging requirements](../../avatar/character-bodies/specifications.md#rigging)

[Automatic skinning transfer](../../avatar/automatic-skinning-transfer.md)</td>
  </tr>

  <tr>
    <td>Facial animation and live heads</td>
    <td>[Basic head creation](../characters/facial-animation/create-basic-heads.md)

[Face accessory creation](../characters/facial-animation/create-face-accessories.md)

[FACS pose references](../../avatar/dynamic-heads/facs-poses-reference.md)</td>
  </tr>
  <tr>
    <td>Testing and validation</td>
    <td>[Calisthenics Tool](calisthenics-tool.md)

[Clothing Validation Tool](../accessories/validation-tool.md)</td>
  </tr>
  <tr>
    <td>Publishing and Marketplace</td>
    <td>[Upload to Marketplace](../../marketplace/publish-to-marketplace.md)

[Marketplace policy](../../marketplace/marketplace-policy.md)

[Fees and commissions](../../marketplace/marketplace-fees-and-commissions.md)</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/art.md) · [Reference home](../../../INDEX.md)
