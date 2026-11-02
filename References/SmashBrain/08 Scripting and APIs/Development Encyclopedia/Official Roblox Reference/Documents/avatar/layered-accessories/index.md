---
title: Layered accessories — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/layered-accessories/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/layered-accessories/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Layered accessories

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/layered-accessories/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

<div
className="container"
style={{ position: "relative", paddingBottom: "56.25%", height: 0, marginBottom: 12 }} >



</div>


A high-level overview of layered accessories on Roblox.













<div
className="container"
style={{ position: "relative", paddingBottom: "56.25%", height: 0, marginBottom: 12 }} >



</div>


Create and sell your first basic layered accessory.









**Layered accessories**, often referred to as **layered clothing**, are 3D assets that stretch and fit on an avatar character's body according to their rigging armature and cage meshes. When users purchase layered accessories on the Marketplace, such as jackets, dresses, and cardigans, they expect it to move with the character's animations and layer appropriately on top of existing clothing the character is wearing.

There are three main layers of a layered accessory that structure how the accessory looks and works on the platform:

- **Mesh & textures** that make up the layered accessory's visual appearance.
- **Rigging armature** that determines how the character moves and animates with the layered accessory.
- **Cage meshes & attachments** that determine how the layered accessory stretches, fits, and layers over the character's body.

While you can create most of these layers manually in third-party modeling tools like [Blender](https://www.blender.org/) or [Maya](https://www.autodesk.com/products/maya/overview), cage meshes and attachments have strict configuration requirements to meet Roblox's technical [layered accessory specifications](specifications.md) that guarantee your layered accessories behave consistently from game to game. Before you create your first custom layered accessory, it's recommended to:

1. Understand the [essential components](#layered-accessory-components) of a layered accessory and how they work together.
1. Review all [resources](#resources) that Roblox provides to standardize and expedite the [creation process](#creation-process), such as Blender and Maya project files, Studio tooling, and step-by-step guides.
1. Follow the [basic layered accessory creation tutorial](../../art/accessories/creating/index.md) that covers how to create your own avatar-ready sweater from scratch in Blender.

Once you have a custom layered accessory, you can import it into Studio and use the Avatar Setup tool to process your creation into an avatar asset that's ready to be sold on the [Marketplace](../../marketplace/index.md).



Unlike layered accessories that stretch and wrap over a target until it fits over the character's body, rigid accessories don't deform and only attach to a specific point on the avatar. For more information, see [Rigid accessories](../rigid-accessories/index.md).





If you are a game developer and are looking for information on manually equipping or configuring layered accessories within a game, such as implementing layered accessories on a non-standard character model, see [Character appearance](../../characters/appearance.md).



## Layered accessory components

All layered accessories are made up of the same fundamental components that allow users to equip 3D items that stretch, fit, and layer over a target character and existing clothing items with consistent behavior **regardless** of the character's [body type](../character-bodies/specifications.md#body-scale).

### Mesh part

<GridContainer numColumns="2">


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Mesh-Jumpsuit-Example.png)  
Jumpsuit layered accessory mesh object.




[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Mesh-ShoulderPads-Example.png)
Shoulder pads layered accessory mesh object.


</GridContainer>

All layered accessories require a single mesh object that represents the accessory's geometry. In Studio, this mesh object is represented as a [MeshPart](../../reference/engine/classes/MeshPart.md) nested under a single [Model](../../reference/engine/classes/Model.md).

### Textures

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Texture-Jumpsuit-Example.png)  
2D texture map for the jumpsuit layered accessory.



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Texture-ShoulderPads-Example.png)
2D texture map for the shoulder pads layered accessory.


</GridContainer>

Textures are image files that define the surface appearance of your layered accessory. You can create textures within a texture painting program or 3D modeling software.

In Studio, you must import textures as image files and set them to [MeshPart](../../reference/engine/classes/MeshPart.md) objects by a child [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) object or the mesh's [TextureID](../../reference/engine/classes/MeshPart.md) property.

### Rigging armature

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Rigging-Example.png)  
To ensure the layered accessory can deform with the character's body, it must be weighted to a rigging armature.



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Rigging-Pose-Example.png)
When the rigging armature is properly set up, the layered accessory moves and bends as the character moves in the 3D space.


</GridContainer>

Inside of the avatar's physical body is a non-rendered rigging armature that allows the character to articulate its limbs. Often referred to as joints or bones, a rigging armature includes skinning data that allows connections between limbs to bend organically, such as the character's knees and elbows. In Studio, this rigging and skinning data is saved to the mesh geometry.

The rigging armature also defines how layered accessories move and deform as the character moves in the 3D space. Using rigging and skinning techniques, you can configure areas of your layered accessories to move naturally with the character's joints, such as a shirt sleeve following the natural movement of the character's elbow and shoulder during a walk cycle.

### Cage meshes

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Inner-Cage-Example.png)  
The inner cage defines the inner surface of the clothing item where the clothes wrap over.



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Outer-Cage-Example.png)
The outer cage defines the outer surface of the clothing item where any additional clothes can wrap and layer over.


</GridContainer>

Cage meshes set the inner and outer surfaces of a layered accessory. For example, the inner cage of a t-shirt defines how a layered accessory t-shirt stretches and fits over a character body, and the outer cage defines how other layered accessories can stretch and fit over the t-shirt itself.

In Studio, these cages are represented by [WrapLayer](../../reference/engine/classes/WrapLayer.md) objects.

### Attachments

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Attachment-Jumpsuit-Example.png)  
The jumpsuit layered accessory's attachment point.



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Attachment-ShoulderPads-Example.png)
The shoulder pads layered accessory's attachment point.


</GridContainer>

Attachment points for layered accessories set which body part the accessory is attached to when the character body ragdolls or dismembers in a game. In Studio, attachment points are represented by [Attachment](../../reference/engine/classes/Attachment.md) objects.



You can automatically generate attachment points for your layered accessories using the [Accessory Fitting Tool](../accessory-fitting-tool.md).



## Creation process

When designing a layered accessory in [Blender](https://www.blender.org/) or [Maya](https://www.autodesk.com/products/maya/overview), you must export all of the avatar components in a single `.fbx` or `.gltf` for import into Studio. Since 3D creation isn't a linear process and always requires reiteration and testing, the process of creating a layered accessory can differ between individuals and various creation workflows.

In general, the creation process follows the following workflow:



<center>Layered Accessory Workflow</center>
<center>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Workflow-Layered.png)</center>


## Resources

There are a variety of resources available for creators of all backgrounds to get started with layered accessory creation. Review the following table for specific topics and resources:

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
    <td>[Create your first layered accessory](../../art/accessories/creating/index.md)</td>
  </tr>
  <tr>
    <td>Reference files</td>
    <td>[Accessory and clothing reference files](../../art/modeling/project-files.md)</td>
  </tr>
  <tr>
    <td>Technical specs</td>
    <td>[.FBX export settings](../../art/modeling/export-requirements.md)

[General mesh specifications](../../art/modeling/specifications.md)

[Accessory specifications](../rigid-accessories/specifications.md)

[Marketplace policy](../../marketplace/marketplace-policy.md)</td>
  </tr>
  <tr>
    <td>Cosmetic creation</td>
    <td>[Accessories overview](../rigid-accessories/index.md)

[Layered clothing overview](index.md)

[Create face accessories](../../art/characters/facial-animation/create-face-accessories.md)

[Accessory Fitting Tool](../accessory-fitting-tool.md)

[Accessory specifications](../rigid-accessories/specifications.md)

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

[Humanoid rigging requirements](../character-bodies/specifications.md#rigging)

[Rigging facial bones](../../art/characters/facial-animation/create-basic-heads.md#rig-and-skin-the-head)

[Auto skin transfer](../automatic-skinning-transfer.md)

[Skin facial bones](../../art/characters/facial-animation/create-basic-heads.md#skin-joints)</td>
  </tr>
  <tr>
    <td>Testing and validation</td>
    <td>[Calisthenics tool](../../art/modeling/calisthenics-tool.md)

[Clothing validation tool](../../art/accessories/validation-tool.md)</td>
  </tr>
  <tr>
    <td>Publishing and Marketplace</td>
    <td>[Upload to Marketplace](../../marketplace/publish-to-marketplace.md)

[Marketplace policy](../../marketplace/marketplace-policy.md)

[Fees and commissions](../../marketplace/marketplace-fees-and-commissions.md)</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
