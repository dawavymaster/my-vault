---
title: Rigging and skinning — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/rigging.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/rigging.md
license: CC-BY-4.0 prose; MIT code samples
---

# Rigging and skinning

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/rigging.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**Rigging** is the process of connecting a mesh with an internal poseable skeleton rig and bone structure. Rigged meshes allow mesh surfaces to rotate and move where internal bones are placed within the model during the modeling process. Rigging is often performed in conjunction with **skinning**, creating a natural looking stretch and bend when models are animated or repositioned. You can create rigged meshes with third-party software such as [Blender](https://www.blender.org) or [Maya](https://www.autodesk.com/products/maya/overview).

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Transform-Demo-Default.mp4)

    
A normal model can only rotate on its pivot point.

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Transform-Demo-Skinned.mp4)

    
A rigged model (or mesh) can rotate with any bone of its associated rig.

  

</GridContainer>

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Head-Rigid-Example.mp4)

    
A rigged model with no skinning data.

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Head-Skinned-Example.mp4)

    
A skinned model that bends organically with the bone rotation.

  

</GridContainer>

See the following resources to learn the basics and intermediate steps required to skin models in Blender:

- [Rig a simple mesh](rig-a-simple-mesh.md)
- [Skin a simple mesh](skin-a-simple-mesh.md)
- [Rig a humanoid model](rig-a-humanoid-model.md)
- [Skin a humanoid model](skin-a-humanoid-model.md)

## Rigs and bones

The **rig**, or bone structure, within a rigged mesh creates additional poseable points for the 3D model in Studio. By rotating or moving the bones of a mesh, the parts of the mesh assigned to those bones can move independently from the rest of the mesh. The assignment of influence between meshes and bones, such as a **LowerLeftArm** bone driving the movement of the **LowerLeftArm** geometry, is set in a third-party application like Blender or Maya. When imported into Studio, Roblox saves this influence assignment data to the [MeshPart](../../reference/engine/classes/MeshPart.md) asset data.

Once you successfully [import](../../parts/meshes.md#import-meshes) a rigged mesh model into Studio, Studio represents this rig structure with [Bone](../../reference/engine/classes/Bone.md) instances that you can then pose and animate. You can view bones in Studio by enabling **Show Constraint Details** from the **View** menu, or when you are using the [Animation Editor](../../animation/editor.md).



When [Bone](../../reference/engine/classes/Bone.md) objects are used in animation, they affect the appearance of the parts but don't change the physical shape in cases such as [collision detection](../../workspace/collisions.md).



<GridContainer numColumns="2">
  

    [Upstream media: A translucent humanoid outline, showing various sphere points where the constraints exist.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Rig-Constraint-Details.jpg)
    
Constraint Details enabled

  

  

    [Upstream media: A translucent humanoid outline, showing 15 pink bones objects over various limbs.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Rig-Bone-Visualization.jpg)
    
When using the Animation Editor

  

</GridContainer>

## Types of rigs

Rigged models use a naming convention starting with "R" and ending with the number of individual meshes that make up the model. This is used to quickly identify the type and number of meshes that a model has. Although R6 and R15 models are common, a model can be of varying subjects, sizes and can have any number of individual meshes, such as a R5, R20, or R200.

- **R1** refers to a single mesh that is rigged, or associated with an internal skeleton structure. Many models, such as a tree or accessory item, are good candidates to be made into an R1 model. Even NPC humanoid characters can be created as R1 models, but they will not be able to take full advantage of the animation and humanoid options available for R15 characters.

  See [Rig a simple mesh](rig-a-simple-mesh.md) for instructions on turning a basic mesh into an R1 model in Blender.

- **R15** typically refers to humanoid models used as player or avatar characters. An R15 model is made up of 15 specific meshes that are parented to a single [R15 rig](../../avatar/character-bodies/specifications.md#rigging). An R15 character model often includes skinning data to allow the model to bend and pose naturally. Roblox uses the R15 standard for all avatars, and requires the [technical specifications](../../avatar/character-bodies/specifications.md) to ensure universal behavior and quality.

  See [Rig a humanoid model](rig-a-humanoid-model.md) for instructions on turning a character model into an R15 humanoid model in Blender.

Related: [Subject index](../../../Indexes/art.md) · [Reference home](../../../INDEX.md)
