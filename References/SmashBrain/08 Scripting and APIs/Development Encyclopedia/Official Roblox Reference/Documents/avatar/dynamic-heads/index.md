---
title: Dynamic heads — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/dynamic-heads/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/dynamic-heads/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Dynamic heads

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/dynamic-heads/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

<center>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/Blocky_And_Goblin_Dynamic_Heads.mp4)

</center>

**Dynamic heads** are rigged avatar character heads that support facial animations and custom expressions. When users purchase dynamic heads on the [Marketplace](https://www.roblox.com/catalog), they can trigger emotes that combine both facial and body animations.

There are four main layers of a dynamic head that structure how the head looks and works on the platform:

- **Mesh & textures** that make up the head's visual appearance.
- **Facial animation data** that determine how the character's face moves and expresses the character's personality and emotions.
- **Cage meshes** that determine how the character's head equips facial accessories that deform with facial expressions, such as facial hair that moves accordingly when the character changes facial expressions.
- **Attachments** that determine how the character's head attaches accessories like hair and hats.

While you can create each of these layers manually in third-party modeling tools like [Blender](https://www.blender.org/) or [Maya](https://www.autodesk.com/products/maya/overview), some have strict configuration requirements to meet Roblox's technical [dynamic head specifications](specifications.md) that guarantee your dynamic head animates consistently from game to game. Before you create your first custom dynamic head, it's recommended to:

1. Understand the [essential components](#dynamic-head-components) of a dynamic head and how they work together.
1. Review all [resources](#resources) that Roblox provides to standardize and expedite the [creation process](#creation-process), such as Blender and Maya project files, Studio tooling, and step-by-step guides.
1. Follow the [basic dynamic head creation tutorial](../../art/characters/facial-animation/create-basic-heads.md) that covers how to add facial joints, apply skinning data, pose joints into expressions, and map poses on a head model in Blender.

Once you have a custom dynamic head, you can import it with a character body into Studio and use the Avatar Setup tool to process your creation into an avatar asset that's ready to be sold on the [Marketplace](../../marketplace/index.md).

## Dynamic head components

All dynamic heads are made up of the same fundamental components that allow users to equip facial accessories that stretch, fit, and layer over a target character's head with consistent behavior.

### Mesh part

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Character-Head-Geo.png)  
Masculine dynamic head mesh object.


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Character-Head-Geo-2.png)  
Feminine dynamic head mesh object.


</GridContainer>

All dynamic heads require a single mesh object that represents the head's geometry. In Studio, this mesh object is represented as a [MeshPart](../../reference/engine/classes/MeshPart.md) object nested under a single [Model](../../reference/engine/classes/Model.md).

### Textures

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Textures-Brown.png)  
Textures apply color and surface details to your character model.



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Textures-Blue.png)
A texture image map's opacity can combine with the [MeshPart.Color](../../reference/engine/classes/MeshPart.md) to apply custom skin tones to characters.


</GridContainer>

Textures are image files that define the surface appearance of your character's head. You can create textures using a texture painting program or 3D modeling software. In Studio, you must import textures as image files and set them to [MeshPart](../../reference/engine/classes/MeshPart.md) objects by a child [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) object or the mesh's [TextureID](../../reference/engine/classes/MeshPart.md) property.

### Face animation data

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Facial-Rig-Visual.png)  
Each avatar character face is rigged and skinned to create various expressions


 
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Facial-Properties.png)
Each pose is mapped to a pose name within the Custom Properties (Extra Attributes in Maya) of the Head_Geo object


</GridContainer>


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Facial-Animation-Timeline.png)
Each required face pose is saved as a keyframe in the animation timeline.



Facial animation data from the character's facial joints allow avatars to express emotions with their eyes, mouth, and teeth. Each character includes facial joints, skinning data, animation timeline data, and mapped pose data that allows these expressions. In Studio, these facial animation elements are represented by a [FaceControls](../../reference/engine/classes/FaceControls.md) instance.

### Cage meshes

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Cage-Mesh-Visual-DH.png)  
Head geometry and cage mesh objects (wireframe)



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Cage-Mesh-Data-Model-2.png)
Cage objects must exist for each of the 15 body parts, including the dynamic head


</GridContainer>

Cage meshes set the invisible outer boundary for facial accessories to stretch and fit over the character's head, allowing facial accessories to deform as the head animates and emotes. In Studio, outer cage mesh objects are represented by a [WrapTarget](../../reference/engine/classes/WrapTarget.md) instance.

If you are caging your own non-template character model, it's important to use one of Roblox's body cage [project files](../resources.md#mannequin-models) to ensure you are using a Roblox standard cage mesh. Removing or adding vertices from this standard mesh can cause issues with how facial accessories deform and import.

### Attachments

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/DH-Attachments-Visual.png)  
Each character has common attachment points for equipping rigid cosmetics


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Attachments-Data-Model-2.png)
Each avatar character must include their associated 19 attachment points, including those on the dynamic head


</GridContainer>

Attachment points set the specific points where rigid accessories and in-game equippable objects attach to the character's head. These are not rendered on the platform, but they are represented visually as spheres in 3D modeling software when you use Roblox's **R15 Rig and Attachments** [project file](../resources.md#project-files).

When you import a rig with these visual representations, the spheres are created as [Attachment](../../reference/engine/classes/Attachment.md) objects using standardized names.



When users wear a layered accessory, the layered accessory isn't attached directly to the attachment, but it does reference the associated attachment point during ragdoll and dismemberment animations.



## Creation process

When designing a dynamic head in [Blender](https://www.blender.org/) or [Maya](https://www.autodesk.com/products/maya/overview), you must export all of the avatar components in a single `.fbx` or `.gltf` for import into Studio. Since 3D creation isn't a linear process and always requires reiteration and testing, the process of creating a dynamic head can differ between individuals and various creation workflows. Some choose to modify a rigged character model to meet Roblox's [dynamic head specifications](specifications.md), while others prefer to create one from scratch.

In general, the creation process follows the following workflow:



<center>Dynamic Head Workflow</center>
<center>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Workflow-DH.png)</center>




Ensure that all assets you create follow Roblox's [Community Standards](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards) and any applicable [Marketplace policies](../../marketplace/marketplace-policy.md).



## Resources

There are a variety of resources available for creators of all backgrounds to get started with dynamic head creation. Review the following table for specific topics and resources:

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
    <td>[Basic dynamic head creation tutorial](../../art/characters/facial-animation/create-basic-heads.md)

[Basic facial accessory creation tutorial](../../art/characters/facial-animation/create-face-accessories.md)</td>
  </tr>
  <tr>
    <td>Reference files</td>
    <td>[Avatar references and project files](../character-bodies/project-files.md)

[Example mesh/model objects](../../art/modeling/project-files.md)

[Dynamic head caging best practices](caging-best-practices.md)

[FACS pose references](facs-poses-reference.md)</td>
  </tr>
  <tr>
    <td>Technical specs</td>
    <td>[Dynamic head specifications](specifications.md)

[General mesh specifications](../../art/modeling/specifications.md)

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
    <td>[PBR textures](../../art/modeling/surface-appearance.md)</td>
  </tr>
  <tr>
    <td>Rigging and skinning</td>
    <td>[Rigging and skinning overview](../../art/modeling/rigging.md)

[Humanoid rig requirements](../character-bodies/specifications.md#rigging)

[Rigging facial bones](../../art/characters/facial-animation/create-basic-heads.md#rig-and-skin-the-head)

[Skinning facial bones](../../art/characters/facial-animation/create-basic-heads.md#skin-joints)

[Automatic Skinning Transfer](../automatic-skinning-transfer.md)</td>
  </tr>
  <tr>
    <td>Animation</td>
    <td>[Animate dynamic heads](../../art/characters/facial-animation/animate-heads.md)</td>
  </tr>
  <tr>
    <td>Testing and validation</td>
    <td>[Test dynamic heads](test.md)

[Validation process](validate.md)</td>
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
