---
title: Rigid accessories — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/rigid-accessories/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/rigid-accessories/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Rigid accessories

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/rigid-accessories/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

<div
className="container"
style={{ position: "relative", paddingBottom: "56.25%", height: 0, marginBottom: 12 }} >



</div>


A high-level overview of rigid accessories on Roblox.













<div
className="container"
style={{ position: "relative", paddingBottom: "56.25%", height: 0, marginBottom: 12 }} >



</div>


Create and sell your first basic rigid accessory.









**Rigid accessories** are 3D objects that attach to attachment points around an avatar character's body. When users purchase rigid accessories on the [Marketplace](https://www.roblox.com/catalog), such as props, weapons, and hats, they can adjust the position and rotation of the item away from the attachment point according to their avatar's body type.

There are two main layers of a rigid accessory that structure how the accessory looks and works on the platform:

- **Mesh & textures** that make up the rigid accessory's visual appearance.
- **Attachments** that determine how the accessory attaches to the character's body.

While you can create the first of these layers manually in third-party modeling tools like [Blender](https://www.blender.org/) or [Maya](https://www.autodesk.com/products/maya/overview), attachments have strict configuration requirements to meet Roblox's technical [rigid accessory specifications](specifications.md) that guarantee your rigid accessories behave consistently from game to game. Before you create your first custom rigid accessory, it's recommended to:

1. Understand the [essential components](#rigid-accessory-components) of a rigid accessory and how they work together.
1. Review all [resources](#resources) that Roblox provides to standardize and expedite the [creation process](#creation-process), such as Blender and Maya project files, Studio tooling, and step-by-step guides.
1. Follow the [basic rigid accessory creation tutorial](../../art/accessories/creating-rigid/index.md) that covers how to convert a simple 3D model into a rigid accessory.

Once you have a custom rigid accessory, you can import it into Studio and use the Avatar Setup tool to process your creation into an avatar asset that's ready to be sold on the [Marketplace](../../marketplace/index.md).



Unlike rigid accessories that don't deform when they attach to a specific point on the avatar, layered accessories stretch and wrap over a target until it fits over the character's body. For more information, see [Layered accessories](../layered-accessories/index.md).



## Rigid accessory components

All rigid accessories are made up of the same fundamental components that allow users to equip 3D items with consistent behavior **according** to the character's [body type](specifications.md#body-scale).



Layered accessories require [additional components](../layered-accessories/index.md) to apply the layerable effect to the 3D item.



### Mesh part

<GridContainer numColumns="2">

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Mesh-Bow-Example.png)
Bow rigid accessory mesh object.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Mesh-Hair-Example.png)
Hair rigid accessory mesh object.


</GridContainer>

All rigid accessories require a single mesh object that represents the accessory's geometry. In Studio, this mesh object is represented as a [MeshPart](../../reference/engine/classes/MeshPart.md) nested under a single [Model](../../reference/engine/classes/Model.md).

### Textures

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Texture-Bow-Example.png)  
2D texture map for the bow rigid accessory.


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Texture-Hair-Example.png)  
2D texture map for the hair rigid accessory.


</GridContainer>

Textures are image files that define the surface appearance of your rigid accessory. You can create textures within a texture painting program or 3D modeling software.

In Studio, you must import textures as image files and set them to [MeshPart](../../reference/engine/classes/MeshPart.md) objects by a child [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) object or the mesh's [TextureID](../../reference/engine/classes/MeshPart.md) property.

### Attachments

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Attachment-Bow-Example.png)  
The bow's attachment point enables the bow to connect to a character's back.


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Attachment-Hair-Example.png)  
The hair's attachment point enables the hair to connect to a character's head.


</GridContainer>

Attachment points define where accessories attach to a character's body. In Studio, attachment points are represented by [Attachment](../../reference/engine/classes/Attachment.md) objects.



You can automatically generate attachment points for your rigid accessories using the [Accessory Fitting Tool](../accessory-fitting-tool.md).



## Creation process

When designing a rigid accessory in [Blender](https://www.blender.org/) or [Maya](https://www.autodesk.com/products/maya/overview), you must export all of the avatar components in a single `.fbx` or `.gltf` for import into Studio. Since 3D creation isn't a linear process and always requires reiteration and testing, the process of creating a rigid accessory can differ between individuals and various creation workflows.

In general, the creation process follows the following workflow:



<center>Rigid Accessory Workflow</center>
<center>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Workflow-Rigid.png)</center>


## Resources

There are a variety of resources available for creators of all backgrounds to get started with rigid accessory creation. Review the following table for specific topics and resources:

<table>
<thead>
  <tr>
    <th>Topic</th>
    <th>Resources</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Tutorials</td>
    <td>[Rigid accessory creation](../../art/accessories/creating-rigid/index.md)</td>
  </tr>
  <tr>
    <td>Reference files</td>
    <td>[Accessory and clothing reference files](../../art/modeling/project-files.md)</td>
  </tr>
  <tr>
    <td>Technical specs</td>
    <td>[.FBX export settings](../../art/modeling/export-requirements.md)

[General mesh specifications](../../art/modeling/specifications.md)

[Rigid accessory specifications](specifications.md)

[Marketplace policy](../../marketplace/marketplace-policy.md)</td>
  </tr>
  <tr>
    <td>Cosmetic creation</td>
    <td>[Rigid accessories overview](index.md)

[Layered clothing overview](../layered-accessories/index.md)


[Accessory Fitting Tool](../accessory-fitting-tool.md)

[Rigid accessory specifications](specifications.md)

[Marketplace requirements](../../marketplace/marketplace-policy.md)</td>
  </tr>
  <tr>
    <td>Texturing</td>
    <td>[Texturing requirements](../../art/modeling/texture-specifications.md)

[PBR textures](../../art/modeling/surface-appearance.md)</td>
  </tr>
  <tr>
    <td>Rigging and skinning</td>
    <td>[Rigging and skinning overview](../../art/modeling/rigging.md)

[Humanoid rig requirements](../character-bodies/specifications.md#rigging)

[Rig facial bones](../../art/characters/facial-animation/create-basic-heads.md#rig-and-skin-the-head)

[Automatic Skin Transfer](../automatic-skinning-transfer.md)

[Skin facial bones](../../art/characters/facial-animation/create-basic-heads.md#skin-joints)</td>
  </tr>
  <tr>
    <td>Publishing and Marketplace</td>
    <td>[Uploading to Marketplace](../../marketplace/publish-to-marketplace.md)

[Marketplace Policy](../../marketplace/marketplace-policy.md)

[Fees and commissions](../../marketplace/marketplace-fees-and-commissions.md)</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
