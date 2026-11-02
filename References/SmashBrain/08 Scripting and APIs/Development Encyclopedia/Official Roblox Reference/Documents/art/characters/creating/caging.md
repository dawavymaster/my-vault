---
title: Caging character head — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/characters/creating/caging.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/caging.md
license: CC-BY-4.0 prose; MIT code samples
---

# Caging character head

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/caging.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Caging** is the process of updating the [cage mesh component](../../../avatar/character-bodies/index.md#cage-meshes) of your avatar character. To allow your character to correctly wear layered accessories, you must update the default template cage mesh object to match the sculpting changes you made to your custom character.

Since this tutorial only applies modeling changes to the head, the caging instructions below only apply to the **Head_OuterCage** object. If you make geometry changes to other parts of the character, you must also adjust those specific **\_OuterCage** objects to match your sculpting changes.



Do not delete any vertices or faces of the provided cages. Destructive modification of the cages can cause import issues and prevent the character model from equipping clothing and cosmetics.



<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Pre-Caging.png)  
Default head cage mesh no longer fits over sculpted head



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Post-Caging.png)
Head cage mesh after adjustment


</GridContainer>



If your character body shape incorporates many changes with different body parts, it may be more efficient to use the [Blender Cage Template](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/reference-files/Body_Cage_Templates.zip). This Blender project file includes a helper full-body `std_cage_deformable` mesh to automatically apply vertex changes to the individual body-part cages at the same time.



To begin caging your character:

1. In the **Layout** tab, hide everything in the Outliner except the `Head_OuterCage` and the `Head_Geo` objects.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Caging-Outer-Cage-Objects.png)
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Caging_01.mp4)


1. With `Head_OuterCage` selected, navigate to **Object Properties** > **Viewport Display** and set the **Display As** to **Wire**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Caging_02.mp4)


1. Switch to **Edit** mode, then enable **X-Axis symmetry** and **Topology Mirror** to ensure you are making symmetrical vertex changes to your cage.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Caging-Symmetry-Settings.png)

1. Using the **Grab** tool (<kbd>G</kbd>), click and grab parts of the cage mesh and align it to fit tightly over the goblin head mesh. Keep the following in mind:

   - **Never delete any of the cage vertices.** Missing vertices can cause errors and issues with equipping clothing accessories.
   - If editing the base of your head cage, ensure that the base of the `Head` cage aligns with the top of the `UpperTorso` cage.
   - In different Select modes, hold <kbd>Shift</kbd> and click multiple vertices/edges/faces to select and edit the geometry.
   - You can verify a tight fit by grabbing vertices and moving them into the `Head_Geo` mesh to check where the meshes intersect and moving the cage vertices until the cage mesh just covers the head mesh.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Caging_03.mp4)


   - Toggle visibility on your different mesh objects to improve visibility and access to vertices.

1. After the wireframe is tightly fitted over the head mesh, set the **Display As** back to **Solid** and spot check and fix any intersecting vertices.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Caging_04.mp4)


Your final product should feature a cage mesh that sits directly over the head mesh without any of the `Head_Geo` geometry intersecting through the solid sections of the cage.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Post-Caging.png)



For a comparison reference, you can download [this version of the tutorial project with caging completed](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/reference-files/checkpoint/3_Goblin-caged.blend).

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
