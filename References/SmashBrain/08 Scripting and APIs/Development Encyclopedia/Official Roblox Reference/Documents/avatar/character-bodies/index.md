---
title: Character bodies — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/character-bodies/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Character bodies

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**Character bodies** for avatars are models with technical components that work together to create a character that can interact with objects in the 3D space and wear cosmetics, clothing, and accessories. There are four main layers of the avatar body that structure how the character looks and moves on the platform:

- **Body parts & textures** that make up the character's visual appearance.
- **Rigging armature** that determines how the character moves.
- **Facial animation data** in the character's head that expresses the character's personality and emotions.
- **Cage meshes & attachments** that determine how the character attaches accessories and wears clothing.

While you can create each of these layers manually in third-party modeling tools like [Blender](https://www.blender.org/) or [Maya](https://www.autodesk.com/products/maya/overview), some have strict configuration requirements to meet Roblox's technical [character specifications](specifications.md) that guarantee your avatar behaves consistently from game to game. Before you create your first custom character body, it's recommended to:

1. Understand the [essential components](#character-body-components) of an avatar's character body and how they work together on the platform.
1. Review all [resources](#resources) that Roblox provides to standardize and expedite the [creation process](#creation-process), such as Blender and Maya project files, Studio tooling, and step-by-step guides.
1. Follow the [basic character creation tutorial](../../art/characters/creating/index.md) that uses Roblox templates in collaboration with common Blender modeling and texturing tools.

Once you have a custom character body model, you can import it into Studio and use the Avatar Setup tool to process your creation into an avatar asset that's ready to be sold on the [Marketplace](../../marketplace/index.md).

## Character body components

All character bodies for avatars are made up of several fundamental components that provide users the functionality and flexibility to interact with their world. Many of these components are never made visible to the user, but they enable powerful avatar features that enhance social and environmental interactions. When creating avatar characters, all of these components are typically created first in your modeling software and then converted to their appropriate Roblox Studio instance on import.

Each avatar character is made up of the following rendered and non-rendered components:



  

### Rendered


<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Body-Parts.png)  
15 separate body part meshes make up the shape and contours of the character.



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Texture-Map.png)
Texture image maps apply a surface color and appearance to the character's skin.


  
</GridContainer>
  

  

### Non-Rendered


<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Rigging.png)  
A rigging armature allows the body parts to properly connect with each other, driving movement, expressions, and animations.



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Facial-Animation-Data.png) 
Facial animation data allows avatars to express virtually all types of facial expressions for chatting and socializing.


</GridContainer>
<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Cage-Mesh.png)  
Cage meshes define the surface where layered accessories can wrap and stretch over.



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Attachments.png)  
Attachment points define where rigid accessories attach to a character.



</GridContainer>
  




### Body parts

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Body-Parts-Visual.png)  
Each avatar character is made up of 15 separate mesh objects



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Body-Parts-Data-Model.png)
These meshes must follow a standard naming convention


</GridContainer>

An avatar's physical body geometry is made up of 15 separate mesh body parts that define the shape and contours of the character:

- Head
- Upper and lower torso
- Left upper arm, lower arm, and hand
- Right upper arm, lower arm, and hand
- Left upper leg, lower leg, and foot
- Right upper leg, lower leg, and foot

In Studio, these geometries are represented as [MeshPart](../../reference/engine/classes/MeshPart.md) objects and are nested under a single [Model](../../reference/engine/classes/Model.md).

### Textures

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Textures-Brown.png)  
Textures apply color and surface details to your character model.



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Textures-Blue.png)
A texture image map's opacity can combine with the [MeshPart.Color](../../reference/engine/classes/MeshPart.md) to apply custom skin tones to characters.


</GridContainer>

Textures are image files that define the surface appearance of your character. You can create textures using a texture painting program or 3D modeling software. In Studio, you must import textures as image files and set them to [MeshPart](../../reference/engine/classes/MeshPart.md) objects by a child [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) object or the mesh's [TextureID](../../reference/engine/classes/MeshPart.md) property.



When texturing parts of your character model's body, ensure that your character model includes a modesty layer over sensitive regions. See [Community Standards](https://en.help.roblox.com/hc/en-us/articles/203313410#safety) for more information on Roblox's policies.



### Rigging armature

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Rigging-Visual.png)  
The rigging armature includes at least 16 bones, 1 for each body part and a root bone. Higher-fidelity rigs can include up to 37 additional bones.



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/specifications/High-Fidelity-LeftHand.png)
Bones must follow a specific hierarchy and naming convention

  
</GridContainer>

Inside of the avatar's physical body is a non-rendered rigging armature that allows the character to articulate its limbs. Often referred to as joints or bones, a rigging armature includes skinning data that allows connections between limbs to bend organically, such as the character's knees and elbows.

[Standard avatar rigs](specifications.md#standard-r15-rigs) (R15) require 15 poseable joints to articulate the character's 15 body parts. However, if you want to create higher-fidelity characters with a greater level of realism, there are up to 37 additional optional joints for [advanced R15 rigs](specifications.md#advanced-r15-rigs) that you can create for articulated hands, shoulders, and spine movements.

In Studio, each joint of the rigging armature is represented by [Bone](../../reference/engine/classes/Bone.md) objects that connect the character's body part [MeshPart](../../reference/engine/classes/MeshPart.md) objects together. [Bone](../../reference/engine/classes/Bone.md) objects must follow a specific hierarchy and naming convention for the avatar to function properly in Studio and on the Marketplace. For more information, see [Rigging](specifications.md#rigging).

### Face animation data

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Facial-Rig-Visual.png)  
Each avatar character face is rigged and skinned to create various expressions


  
 
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Facial-Properties.png)
Each pose is mapped to a pose name within the Custom Properties (Extra Attributes in Maya) of the Head_Geo object


</GridContainer>


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Facial-Animation-Timeline.png)
Each required face pose is saved as a keyframe in the animation timeline.



Facial animation data from either the character's rigging armature or facial joints allow avatars to express emotions with their eyes, mouth, and teeth. Each character includes facial joints, skinning data, animation timeline data, and mapped pose data that allows these expressions. In Studio, these facial animation elements are represented by a [FaceControls](../../reference/engine/classes/FaceControls.md) instance.

### Cage meshes

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Cage-Mesh-Visual.png)  
Head and Upper Torso cage mesh objects (wireframe)



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Cage-Mesh-Data-Model.png)
Cage objects must exist for each of the 15 body parts


</GridContainer>

Cage meshes set the invisible outer boundary for layered accessories to stretch and fit over body parts, allowing clothes to fit over models of different shapes and sizes without you having to remodel the clothing item each time. In Studio, outer cage mesh objects are represented by a [WrapTarget](../../reference/engine/classes/WrapTarget.md) instance.

If you are caging your own non-template character model, it's important to use one of Roblox's body cage [project files](../resources.md#mannequin-models) to ensure you are using a Roblox standard cage mesh. Removing or adding vertices from this standard mesh can cause issues with clothing fit and import.

### Attachments

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Attachments-Visual.png)  
Each character has common attachment points for equipping rigid cosmetics



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Attachments-Data-Model.png)
Each avatar character must include their associated 19 attachment points


</GridContainer>

Attachment points set the specific points where rigid accessories and in-game equippable objects attach to the character's body. These are not rendered on the platform, but they are represented visually as spheres in 3D modeling software when you use Roblox's **R15 Rig and Attachments** [project file](../resources.md#project-files).

When you import a rig with these visual representations, the spheres are created as [Attachment](../../reference/engine/classes/Attachment.md) objects using standardized names.



When users wear a layered accessory, the layered accessory isn't attached directly to the attachment, but it does reference the associated attachment point during ragdoll and dismemberment animations.



## Creation process

When designing a character body in [Blender](https://www.blender.org/) or [Maya](https://www.autodesk.com/products/maya/overview), you must export all of the avatar components in a single `.fbx` or `.gltf` for import into Studio. Since 3D creation isn't a linear process and always requires reiteration and testing, the process of creating an avatar character model can differ between individuals and various creation workflows.

In general, the creation process follows these typical workflows:

<GridContainer numColumns="2">
  
<center>**Basic Creation with Templates**</center>
Customize a [character body template](../../art/characters/creating/index.md) that already includes all the necessary components.[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Workflow-Bodies-Templates.png)


  
<center>**Advanced Creation from Scratch**</center>
Create characters from scratch, allowing full customization of the avatar character's components.[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Workflow-Bodies-Traditional.png)

</GridContainer>



Ensure that all assets you create follow Roblox's [Community Standards](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards) and any applicable [Marketplace policies](../../marketplace/marketplace-policy.md).



## Resources

There are a variety of resources available for creators of all backgrounds to get started with character creation. Review the following table for specific topics and resources:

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
    <td>[Basic character creation tutorial](../../art/characters/creating/index.md)</td>
  </tr>
  <tr>
    <td>Reference files</td>
    <td>[Avatar references and project files](project-files.md)

[Example mesh/model objects](../../art/modeling/project-files.md)</td>
  </tr>
  <tr>
    <td>Technical specs</td>
    <td>[.FBX export settings](export.md)

[Avatar specifications](specifications.md)

[General mesh specifications](../../art/modeling/specifications.md)

[Accessory specifications](../rigid-accessories/specifications.md)

[Marketplace policy](../../marketplace/marketplace-policy.md)</td>
  </tr>
  <tr>
    <td>Cosmetic creation</td>
    <td>[Accessories overview](../rigid-accessories/index.md)

[Creating face accessories](../../art/characters/facial-animation/create-face-accessories.md)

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

[Humanoid rig requirements](specifications.md#rigging)

[Rigging facial bones](../../art/characters/facial-animation/create-basic-heads.md#rig-and-skin-the-head)

[Automatic Skinning Transfer](../automatic-skinning-transfer.md)

[Skinning facial bones](../../art/characters/facial-animation/create-basic-heads.md#skin-joints)</td>
  </tr>

  <tr>
    <td>Facial animation and live heads</td>
    <td>[Basic head creation](../../art/characters/facial-animation/create-basic-heads.md)

[Face accessory creation](../../art/characters/facial-animation/create-face-accessories.md)

[FACS pose references](../dynamic-heads/facs-poses-reference.md)</td>
  </tr>
  <tr>
    <td>Testing and validation</td>
    <td>[Calisthenics Tool](../../art/modeling/calisthenics-tool.md)

[Clothing Validation Tool](../../art/accessories/validation-tool.md)</td>
  </tr>
  <tr>
    <td>Publishing and Marketplace</td>
    <td>[Uploading to Marketplace](../../marketplace/publish-to-marketplace.md)

[Marketplace policy](../../marketplace/marketplace-policy.md)

[Fees and commissions](../../marketplace/marketplace-fees-and-commissions.md)</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
