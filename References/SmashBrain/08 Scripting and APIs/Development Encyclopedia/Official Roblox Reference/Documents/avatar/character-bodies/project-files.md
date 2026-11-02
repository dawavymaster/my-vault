---
title: Character body reference files — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/character-bodies/project-files.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/project-files.md
license: CC-BY-4.0 prose; MIT code samples
---

# Character body reference files

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/project-files.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The following project files and templates are specifically helpful when creating a character body for an avatar. For a comprehensive list of Roblox's official downloadable content for avatars, such as rigid and layered accessory templates, see [Resources](../resources.md).

## Project files

The following `.fbx`, `.blend`, and `.ma` project files are available to use as examples, boilerplate, or as a reference for your own custom character bodies for avatars:



  

### Models



**Advanced R15 rigs**

The following [advanced R15 rigs](specifications.md#advanced-r15-rigs) include additional bones or joints for a higher level of realism with articulated hands, shoulders, and spine movements.

<table>
<thead>
  <tr>
    <th width="50%"><b>File name</b></th>
    <th width="50%"><b>Description</b></th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><a href="../../assets/art/reference-files/Mannequin-HigherFidelity.zip" download>Mannequin-HigherFidelity.zip</a></td>
    <td>A comprehensive `.zip` folder of a AA avatar-ready character body, including a dynamic head, fingers, layered accessories, and 2K PBR textures.</td>
  </tr>
  <tr>
    <td><a href="../../assets/art/reference-files/Robuta-HigherFidelity.zip" download>Robuta-HigherFidelity.zip</a></td>
    <td>A comprehensive `.zip` folder of an anime-style, avatar-ready character body, including a dynamic head, fingers, rigid and layered accessories, and 2K PBR textures.</td>
  </tr>
  <tr>
    <td><a href="../../assets/art/reference-files/HipToBeSquare-HigherFidelity.zip" download>HipToBeSquare-HigherFidelity.zip</a></td>
    <td>A comprehensive `.zip` folder of a blocky-style, avatar-ready character body, including a dynamic head, fingers, rigid and layered accessories, and color, roughness, and metal PBR textures.</td>
  </tr>
  <tr>
    <td><a href="../../assets/art/reference-files/Roxie-HigherFidelity.zip" download>Roxie-HigherFidelity.zip</a></td>
    <td>A comprehensive `.zip` folder of an avatar-ready character with an [Rthro Normal](specifications.md#normal) body, including a dynamic head, fingers, rigid and layered accessories, and PBR textures. When you import this model, set **Rig Scale** to **Rthro Narrow**.</td>
  </tr>
</tbody>
</table>

**Standard R15 rigs**

The following [standard R15 rigs](specifications.md#standard-r15-rigs) include the standard amount of bones or joints.

<table>
<thead>
  <tr>
    <th width="50%"><b>File name</b></th>
    <th width="50%"><b>Description</b></th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><a href="../../assets/modeling/skinned-meshes/Lola.fbx" download>Lola.fbx</a></td>
    <td>A skinned character with a [standard R15 rig](specifications.md#standard-r15-rigs) created from the <a href="../../art/modeling/skin-a-humanoid-model.md">Skin a humanoid model</a> guide. Since this reference model doesn't yet have [inner and outer cage mesh data](specifications.md#inner-and-outer-cages), this model can't equip layered accessories.</td>
  </tr>
  <tr>
    <td><a href="../../assets/avatar/dynamic-heads/reference-files/Fish-Person.zip" download>Fish-Person.zip</a></td>
    <td>A rigged and skinned humanoid character model with a full body cage, facial animation rig, and associated PBR texture maps.</td>
  </tr>
    <tr>
    <td><a href="../../assets/avatar/dynamic-heads/reference-files/BlockyCharacter.fbx" download>BlockyCharacter.fbx</a></td>
    <td>A Blocky character model with an [animatable head](../dynamic-heads/index.md) and a full body cage.</td>
  </tr>
    <tr>
    <td><a href="../../assets/avatar/dynamic-heads/reference-files/GoblinCharacter.zip" download>GoblinCharacter.zip</a></td>
    <td>A Goblin character model with an [animatable head](../dynamic-heads/index.md) and a full body cage.</td>
  </tr>
    <tr>
    <td><a href="../../assets/art/reference-files/ClassicMannequin.fbx" download>ClassicMannequin.fbx</a></td>
    <td>A [classic](specifications.md#classic) body type blank mannequin to use in Studio or your modeling application.</td>
  </tr>
  <tr>
    <td><a href="../../assets/art/reference-files/ClassicMannequin_With-Cages.fbx" download>ClassicMannequin_With-Cages</a></td>
    <td>A [classic](specifications.md#classic) body type blank mannequin with **body cages** to use in Studio or your modeling application for clothing design. Due to unconfigured cage objects, this file may not import correctly into Studio until modified.</td>
  </tr>
  <tr>
    <td><a href="../../assets/art/reference-files/RthroMannequin.fbx" download>RthroMannequin.fbx</a></td>
    <td>An [Rthro Normal](specifications.md#normal) body type blank mannequin to use in Studio or your modeling application.</td>
  </tr>
  <tr>
    <td><a href="../../assets/art/reference-files/RthroMannequin_With-Cages.fbx" download>RthroMannequin_With-Cages.fbx</a></td>
    <td>An [Rthro Normal](specifications.md#normal) body type blank mannequin with **body cages** to use in Studio or your modeling application for clothing design to use in Studio or your modeling application. Due to unconfigured cage objects, this file may not import correctly into Studio until modified.</td>
  </tr>
  <tr>
    <td><a href="../../assets/art/reference-files/RthroSlenderMannequin.fbx" download>RthroSlenderMannequin.fbx</a></td>
    <td>An [Rthro Slender](specifications.md#slender) body type blank mannequin to use in Studio or your modeling application.</td>
  </tr>
  <tr>
    <td><a href="../../assets/art/reference-files/RthroSlenderMannequin_With-Cages.fbx" download>RthroSlenderMannequin_With-Cages.fbx</a></td>
    <td>An [Rthro Slender](specifications.md#slender) body type blank mannequin with **body cages** to use in Studio or your modeling application to use in Studio or your modeling application for clothing design. Due to unconfigured cage objects, this file may not import correctly into Studio until modified.</td>
  </tr>
</tbody>
</table>

  

  

### Blender


  <table>
  <thead>
  <tr>
    <th width="50%"><b>File</b></th>
    <th width="50%"><b>Description</b></th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td><a href="../../assets/modeling/meshes/reference-files/Rig_and_Attachments_Templates.zip" download>Rig_and_Attachments_Template.blend</a></td>
    <td>Starting rigging armature template for Blender. Contains a [standard R15 rig](specifications.md#standard-r15-rigs) with correct naming conventions and attachment points. Use this template for rigging character bodies and layered accessories.</td>
  </tr>
  <tr>
    <td><a href="../../assets/modeling/meshes/reference-files/Body_Cage_Templates.zip" download>Body_Cage_Template.blend</a></td>
    <td>Starting template for Blender, includes individual cages for each of the character's 15 humanoid body parts. Use this template for caging your character bodies.
 
 
To save time, edit the full-body `std_cage_deformable` mesh to automatically apply vertex changes to the individual body part meshes. When importing the `.fbx` into Studio, you can remove this helper mesh.
</td>
  </tr>
  <tr>
    <td><a href="../../assets/modeling/meshes/reference-files/Combined_Templates.zip" download>Combined-Template.blend</a></td>
    <td>Template file containing all content from previous templates, includes a rigging armature, body cages, and attachment points. Use this template to rig and cage character bodies and accessories.</td>
  </tr>
</tbody>
</table>

  

  

### Maya


  <table>
<thead>
  <tr>
    <th width="50%"><b>File</b></th>
    <th width="50%"><b>Description</b></th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><a href="../../assets/modeling/meshes/reference-files/Rig_and_Attachments_Templates.zip" download>Rig_and_Attachments_Template.ma</a></td>
    <td>Starting rigging armature template for Maya. Contains a [standard R15 rig](specifications.md#standard-r15-rigs) with correct naming conventions and attachment points. Use this template for creating character bodies and layered accessories.</td>
  </tr>
  <tr>
    <td><a href="../../assets/modeling/meshes/reference-files/Body_Cage_Templates.zip" download>Body_Cage_Template.ma</a></td>
    <td>Starting template for Maya, includes individual cages for each of the character's 15 humanoid body parts. Use this template for caging your character bodies.
 
 
To save time, edit the full-body `std_cage_deformable` mesh to automatically apply vertex changes to the individual body part meshes. When importing the `.fbx` into Studio, you can remove this helper mesh.
</td>
  </tr>
  <tr>
    <td><a href="../../assets/modeling/meshes/reference-files/Combined_Templates.zip" download>Combined-Template.ma</a></td>
    <td>Template file containing all content from previous templates, includes a rigging armature, body cages, and attachment points. Use this template to rig and cage character bodies and accessories.</td>
  </tr>

</tbody>
</table>

  

  

### General


  

  The following `.fbx` files were exported from Maya for use in modeling applications. If you are using Blender or Maya in your workflow, use the specific template files for those programs instead of the following files.
  

    <table>
<thead>
  <tr>
    <th width="50%"><b>File</b></th>
    <th width="50%"><b>Description</b></th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><a href="../../assets/modeling/meshes/reference-files/Rig_and_Attachments_Templates.zip" download>Rig_and_Attachments_Template.fbx</a></td>
    <td>Starting rigging armature template for general modeling software. Contains a [standard R15 rig](specifications.md#standard-r15-rigs) with correct naming conventions and attachment points. Use this template for creating character bodies and layered accessories.</td>
  </tr>
  <tr>
    <td><a href="../../assets/modeling/meshes/reference-files/Body_Cage_Templates.zip" download>Body_Cage_Template.fbx</a></td>
    <td>Starting template for general modeling software, includes individual cages for each of the character's 15 humanoid body parts. Use this template for caging your character bodies.
 
 
To save time, edit the full-body `std_cage_deformable` mesh to automatically apply vertex changes to the individual body part meshes. When importing the `.fbx` into Studio, you can remove this helper mesh.
</td>
  </tr>

</tbody>
</table>
  




## Templates

If you are creating custom character body models, you can choose from a variety of starting templates that best match your final design to save time on creating the [avatar components](index.md#character-body-components). For important information on using these template files, see [Create with templates](../../art/characters/creating/index.md#template-files).

Each `.zip` contains a `.blend`, `.fbx`, and PBR texture `.png` files for that template model. If using Blender or following the [template creation guides](../../art/characters/creating/index.md), use the `.blend` project.



If you are using Roblox's avatar template files, you must perform the [cleanup steps](../../art/characters/creating/combine-head-geometry.md) in order for the assets to properly validate before publishing to the Marketplace.





  

### Head Shapes


  <GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Round-Head-Templates.png)
<center>Round</center>


  

  


  Female: <a href="../../assets/art/reference-files/RoundFemale.zip">RoundFemale.zip</a> 

  Male: <a href="../../assets/art/reference-files/RoundMale.zip">RoundMale.zip</a>
  

  </GridContainer>
  <GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Square-Head-Templates.png)
<center>Square</center>


  

  


  Female: <a href="../../assets/art/reference-files/SquareFemale.zip">SquareFemale.zip</a> 

  Male: <a href="../../assets/art/reference-files/SquareMale.zip">SquareMale.zip</a>
  

  </GridContainer>
  <GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Muzzle-Head-Templates.png)
<center>Muzzle</center>


  

  


  Female: <a href="../../assets/art/reference-files/MuzzleFemale.zip">MuzzleFemale.zip</a> 

  Male: <a href="../../assets/art/reference-files/MuzzleMale.zip">MuzzleMale.zip</a>
  

  </GridContainer>
  




### Realistic


  <GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/SemiRealistic-Templates.png)
<center>Realistic</center>


  

  Female: <a href="../../assets/art/reference-files/SemiRealisticFemale.zip">SemiRealisticFemale.zip</a> 

  Male: <a href="../../assets/art/reference-files/SemiRealisticMale.zip">SemiRealisticMale.zip</a>
  

  </GridContainer>
  

  

### Anime


  <GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Anime-Templates.png)
<center>Anime</center>


  

   Female: <a href="../../assets/art/reference-files/AnimeFemale.zip">AnimeFemale.zip</a> 

   Male: <a href="../../assets/art/reference-files/AnimeMale.zip">AnimeMale.zip</a>  
  

  </GridContainer>
  

    

### Stylized


  <GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Stylized-Templates.png)
<center>Stylized</center>


  

   Single body: <a href="../../assets/art/reference-files/StylizedHuman.zip">Stylized.zip</a>  
  

  </GridContainer>
  

  

### Caricature


  <GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Caricature-Templates.png)
<center>Caricature</center>


  

  Single body: <a href="../../assets/art/reference-files/Caricature.zip">Caricature.zip</a>
  

  </GridContainer>

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
