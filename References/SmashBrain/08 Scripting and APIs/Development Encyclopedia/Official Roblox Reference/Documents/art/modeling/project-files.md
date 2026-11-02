---
title: Modeling project files and references — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/project-files.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/project-files.md
license: CC-BY-4.0 prose; MIT code samples
---

# Modeling project files and references

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/project-files.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The following `.fbx`, `.blend`, and `.ma` project files are available to use as templates or as reference:











<center>Maple leaf tree</center>


<center> [Upstream media: A green maple tree mesh](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Tree-Resource.png) </center>




A skinned tree model with the soil, branches, and leaves as separate meshes bound to a single armature. This is packaged with UV textures that can be applied with [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md). This is an advanced version of the tree model used in the <a href="../../art/modeling/skin-a-simple-mesh.md">Skin a simple mesh</a> guide.




<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
  <Button href="../../assets/modeling/skinned-meshes/MapleLeafTree_S3.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"0px;"}}>Download</Button>
</CardActions>












<center>Shoebot</center>


<center> [Upstream media: A white round robot with arms and orange trim.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Shoebot-Resource.png) </center>




A robot non-player character used in the <a href="https://www.roblox.com/games/7208091524/Beyond-the-Dark-Vistech-Showcase">Beyond The Dark</a> showcase.




<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
  <Button href="../../assets/modeling/meshes/reference-files/shoebot-base-model.fbx" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"0px;"}}>Download</Button>
</CardActions>












<center>Creature</center>


<center> [Upstream media: A black and blue alien creature with tentacles.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Creature-Resource.png) </center>




Creature model from the <a href="https://www.roblox.com/games/7208091524/Beyond-the-Dark-Vistech-Showcase">Beyond The Dark</a> showcase. This model is made up of 11 meshes and over 50 bones.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
  <Button href="../../assets/modeling/skinned-meshes/CreatureModel.fbx" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"0px;"}}>Download</Button>
</CardActions>








## Avatar and accessories

The following include examples and templates utilizing Roblox's required [avatar components](../../avatar/character-bodies/index.md#character-body-components). Many of these project files and references require additional configuration in your modeling software before importing into Studio as a complete avatar character. See [Character bodies](../../avatar/character-bodies/index.md) for additional resources and template usage instruction.

### References











<center>Fish person</center>


<center> [Upstream media: A blue-green scaly creature with a bulb-ish head ornament.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Fish-Person-Resource.png) </center>




A rigged and skinned humanoid character model with a full body cage, facial animation rig, and associated PBR texture maps. 

 If this asset were to be uploaded to the Marketplace, the bulb antenna must be a separate head accessory and not part of the character's head geometry.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/avatar/dynamic-heads/reference-files/Fish-Person.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download</Button>
</CardActions>













<center>Goblin</center>


<center> [Upstream media: A brown goblin with bright green eyes.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Goblin-Resource.png) </center>




A rigged and skinned humanoid character model with a full body cage, facial animation rig.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/avatar/dynamic-heads/reference-files/GoblinCharacter.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download</Button>
</CardActions>













<center>Blocky</center>


<center> [Upstream media: A colorless blocky-like character.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Blocky-Resource.png) </center>




A Blocky character model with an animatable head and a full body cage.








<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/avatar/dynamic-heads/reference-files/BlockyCharacter.fbx" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download</Button>
</CardActions>














<center>Lola</center>


<center> [Upstream media: A pink-haired character complete with brown jacket, goggles, leggings, and pants.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Lola-Resource.png) </center>




A skinned R15 avatar character created from the <a href="../../art/modeling/skin-a-humanoid-model.md">Skin a humanoid model</a> guide. Since this reference model doesn't yet have [inner and outer cage mesh data](../../avatar/character-bodies/specifications.md#outer-cages), this model can't equip layered accessories.








<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/modeling/skinned-meshes/Lola.fbx" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download</Button>
</CardActions>














<center>Tshirt - uncaged</center>


<center> [Upstream media: A tie-dye tshirt with a rainbow of colors in a general spiral toward the torso.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Tshirt-Resource.png) </center>




Uncaged example clothing ready for caging in a 3D modeling software.




<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
  <Button href="../../assets/accessories/reference-files/Tshirt-model.fbx" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download</Button>
</CardActions>













<center>Clothing examples</center>


<center> [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Generic-Icon.png) </center>




Caged 3D accessory models and associated PBR textures. Ready for import into Studio or in a modeling tool.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/accessories/reference-files/Additional-FBX-assets.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download</Button>
</CardActions>














<center>Caging Examples</center>


<center> [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Additional-Caging-Examples.png) </center>




Additional caged clothing items from How to cage Roblox's 3D [clothing video guide](https://www.youtube.com/watch?v=QwZaA9Gc-WQ).





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/accessories/reference-files/Caging-examples.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download</Button>
</CardActions>














<center>Classic mannequin</center>


<center> [Upstream media: A white untextured mannequin in the blocky style.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Body-Scale-Classic.png) </center>




A blank mannequin using Roblox's [Classic](../../avatar/character-bodies/specifications.md#classic) avatar proportions. 
 
Use this reference to aid your creation process for accessories, clothing, and characters in third-party applications.
 
 The caged `.fbx` contains the individual outer body cages for the body and may not import correctly into Studio without modification.




<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/art/reference-files/ClassicMannequin.fbx" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Model</Button>

<Button href="../../assets/art/reference-files/ClassicMannequin_With-Cages.fbx" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>With cage</Button>
</CardActions>













<center>Rthro mannequin</center>


<center> [Upstream media: A white untextured mannequin in a larger build humanoid style.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Body-Scale-Rthro-Normal.png) </center>




A blank mannequin using Roblox's [Rthro Normal](../../avatar/character-bodies/specifications.md#normal) avatar proportions. 
 
Use this reference to aid your creation process for accessories, clothing, and characters in third-party applications.
 
 The caged `.fbx` contains the individual outer body cages for the body and may not import correctly into Studio without modification.




<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/art/reference-files/RthroMannequin.fbx" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Model</Button>

<Button href="../../assets/art/reference-files/RthroMannequin_With-Cages.fbx" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>With cage</Button>
</CardActions>













<center>Rthro slender mannequin</center>


<center> [Upstream media: A white untextured mannequin in a slimmer build humanoid style.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Body-Scale-Rthro-Slender.png) </center>




A blank mannequin using Roblox's [Rthro Slender](../../avatar/character-bodies/specifications.md#slender) proportions. 
 
Use this reference to aid your creation process for accessories, clothing, and characters in third-party applications.
 
 The caged `.fbx` contains the individual outer body cages for the body and may not import correctly into Studio without modification.




<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/art/reference-files/RthroSlenderMannequin.fbx" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Model</Button>

<Button href="../../assets/art/reference-files/RthroSlenderMannequin_With-Cages.fbx" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>With cage</Button>
</CardActions>








## Templates

These project files require additional configuration before they are ready for Studio import. See [Create with templates](../characters/creating/index.md) for additional information.



If you are using Roblox's avatar template files, you must perform the [cleanup steps](../characters/creating/combine-head-geometry.md) in order for the assets to properly validate before publishing to the Marketplace.















[Upstream media: A male and female presenting pair with a prominently round shaped head.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Round-Head-Templates.png)




Blender and .fbx template files with pre-baked avatar components.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/art/reference-files/RoundMale.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Male</Button>

<Button href="../../assets/art/reference-files/RoundFemale.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Female</Button>
</CardActions>















[Upstream media: A male and female presenting pair with a prominently square shaped head.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Square-Head-Templates.png)




Blender and .fbx template files with pre-baked avatar components.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/art/reference-files/SquareMale.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Male</Button>

<Button href="../../assets/art/reference-files/SquareFemale.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Female</Button>

</CardActions>















[Upstream media: A male and female presenting pair with a prominently elongated snout and mouth.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Muzzle-Head-Templates.png)




Blender and .fbx template files with pre-baked avatar components.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/art/reference-files/MuzzleMale.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Male</Button>

<Button href="../../assets/art/reference-files/MuzzleFemale.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Female</Button>

</CardActions>














[Upstream media: A male and female presenting pair with realistic body proportions and facial shape.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/SemiRealistic-Templates.png)




Blender and .fbx template files with pre-baked avatar components.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/art/reference-files/SemiRealisticMale.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Male</Button>

<Button href="../../assets/art/reference-files/SemiRealisticFemale.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Female</Button>

</CardActions>














[Upstream media: A male and female presenting pair with larger anime-like eyes and prominently oval shaped faces.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Anime-Templates.png)




Blender and .fbx template files with pre-baked avatar components.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/art/reference-files/AnimeMale.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Male</Button>

<Button href="../../assets/art/reference-files/AnimeFemale.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Female</Button>

</CardActions>














[Upstream media: A humanoid cartoonish figure with exaggerated features, including a prominent forehead, nose, and chin.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Caricature-Templates.png)




Blender and .fbx template files with pre-baked avatar components.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/art/reference-files/Caricature.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download</Button>

</CardActions>














[Upstream media: A cartoonish figure with a round head and exaggerated forehead.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Stylized-Templates.png)




Blender and .fbx template files with pre-baked avatar components.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/art/reference-files/StylizedHuman.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download</Button>
</CardActions>








### Project files











<center>R15 rig and attachments</center>


<center> [Upstream media: A Blender visualization of bones and attachment meshes in a neutral humanoid pose.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Rig-And-Attachments-Resource.png) </center>




[Standard R15 rig](../../avatar/character-bodies/specifications.md#standard-r15-rigs) template for Blender. Use this template for rigging **bodies** and **clothing** items.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
  <Button href="../../assets/modeling/meshes/reference-files/Rig_and_Attachments_Templates.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download (.blend, .ma, .fbx)</Button>
</CardActions>












<center>Cages for clothing</center>


<center> [Upstream media: A humanoid shaped mesh in a neutral A-pose.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Clothing-Cage-Resource.png) </center>




Project files for creation, includes a full-body inner and outer cage mesh for creation of **clothing** items.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
  <Button href="../../assets/modeling/meshes/reference-files/Clothing_Cage_Templates.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download (.blend, .ma, .fbx)</Button>
</CardActions>












<center>Cages for bodies</center>


<center> [Upstream media: A humanoid shaped mesh in a neutral A-pose. Each section of the mesh is colored differently based on the body part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Body-Cages-Resource.png) </center>




Project files for creation, includes the 15 individual body part cages required for caging your avatar **bodies**.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
  <Button href="../../assets/modeling/meshes/reference-files/Body_Cage_Templates.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download (.blend, .ma, .fbx)</Button>

</CardActions>












<center>Combined project files</center>


<center> [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Generic-Icon.png) </center>




Template file containing all content from previous templates, includes rig skeleton, body cages, attachment points. 
 
 Use this template to rig and cage bodies and clothing.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
  <Button href="../../assets/modeling/meshes/reference-files/Combined_Templates.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Download (.blend, .ma, .fbx)</Button>

</CardActions>








### Add-ons and tools











<center>Blender Studio plugin</center>


<center> [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Generic-Icon.png) </center>




Open-source Blender Studio add-on that allows you to upload assets directly from Blender to Studio.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
  <Button href="../../art/modeling/roblox-blender-plugin.md" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"0px;"}}>Link to Github</Button>
</CardActions>













<center>Blender validation tool</center>


<center> [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Generic-Icon.png) </center>




Blender add-on for verifying avatar technical compatibility before importing into Studio.




<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../art/accessories/validation-tool.md" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"0px;"}}>Link to instructions</Button>
</CardActions>













<center>Blender Calisthenics tool</center>


<center> [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Generic-Icon.png) </center>




Blender add-on for checking skinning data on characters and clothing.





<CardActions style={{position: 'absolute', bottom: 0, width: '100%'}}>
<Button href="../../assets/modeling/skinned-meshes/calisthenic-tool/CalisthenicsTool.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"0"}}>Link to instructions</Button>
</CardActions>

Related: [Subject index](../../../Indexes/art.md) · [Reference home](../../../INDEX.md)
