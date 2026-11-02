---
title: Test character bodies — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/character-bodies/test.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/test.md
license: CC-BY-4.0 prose; MIT code samples
---

# Test character bodies

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/test.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

To ensure your character bodies for avatars can move, interact with objects in the 3D space, and wear cosmetics, clothing, and accessories, it's important to periodically test their components in both your third-party modeling tool and in Studio as you iterate on their design. By testing often, you can save yourself a lot of time in having to rework time-intensive processes like rigging, skinning, and caging.

Whether you are using a [template character](../resources.md#templates) or [project file](../resources.md#project-files) as a basis for your character body, reference the following tables for common tests and resources you can use throughout the creation process to comprehensively quality check each component of your character models.



  

### Blender Tests



  

  You can apply the following workflows with any 3D modeling software, though certain interfaces and instructions may differ between platforms. For more information, see [Test character bodies in Blender](test-blender.md).
  


<table>
<thead>
  <tr>
    <th style={{width:"40%"}}>Component</th>
    <th>Testing recommendations</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Body-Parts.png) 
<center>**Body Parts**</center></td>
    <td>When modeling, confirm that your character's geometry follows Roblox's [geometry specifications](specifications.md#geometry).</td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Texture-Map.png) 
<center>**Textures**</center></td>
    <td>When texturing, confirm that your character's textures follow Roblox's [texture specifications](specifications.md#textures). </td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Rigging.png) 
<center>**Rigging**</center></td>
    <td>Use Blender's [posing tools](test-blender.md#skinning-data) to check the rigging and skinning quality of your character's body.
</td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Facial-Animation-Data.png) 
<center>**Face Animation**</center></td>
    <td>Confirm that your character's [FACS data](test-blender.md#facial-animation-data) is present and correctly configured.</td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Cage-Mesh.png) 
<center>**Cage Mesh**</center></td>
    <td>Manually verify that your cage meshes completely and tightly cover your character model and follow Roblox's [outer cage specifications](specifications.md#outer-cages).</td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Component-Attachments.png) 
<center>**Attachments**</center></td>
    <td>Manually verify that your attachment points are correctly positioned and follow Roblox's [attachment specifications](specifications.md#attachments).</td>
  </tr>
</tbody>
</table>
  

  

### Studio Tests



  

  Roblox provides an uncopylocked testing place file that includes quick access to various environments and testing features. For more information, see [Test character bodies in Studio](test-studio.md).
  


<table>
<thead>
  <tr>
    <th style={{width:"40%"}}>Component</th>
    <th>Testing recommendations</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Testing-Emotes.png) 
<center>**Body Parts**</center></td>
    <td>Test how your character's body parts [move and animate](test-studio.md#movement-and-animation) in the 3D space.</td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Testing-Skin-Tone.png) 
<center>**Textures**</center></td>
    <td>Test how your character looks in [various lighting environments and skin tone colors](test-studio.md#lighting-and-color).</td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Testing-Outdoor-Environment.png) 
<center>**Rigging**</center></td>
    <td>Use [animations and testing environments](test-studio.md#movement-and-animation) to verify your character's rigging, skinning, and movement quality.</td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Testing-Face-Animation.png) 
<center>**Face Animation**</center></td>
    <td>[Cycle through various facial animations](test-studio.md#movement-and-animation) to ensure your character can perform common expressions.</td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Testing-Clothing-Try-On.png) 
<center>**Cage Mesh**</center></td>
    <td>[Equip various clothing items](test-studio.md#clothing-and-accessories) to check for fit and for any unexpected cosmetic issues.</td>
  </tr>
  <tr>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Testing-Clothing.png) 
<center>**Attachments**</center></td>
    <td>[Equip various accessory items](test-studio.md#clothing-and-accessories) to verify rigid accessory placement and orientation.</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
