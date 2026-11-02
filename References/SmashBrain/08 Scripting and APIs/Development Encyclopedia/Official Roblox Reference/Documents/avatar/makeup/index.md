---
title: Makeup — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/makeup/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/makeup/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Makeup

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/makeup/index.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**Makeup** is a cosmetic item that you can apply to a face of an avatar or non-playable character for additional creative expression, such as traditional makeup art (e.g., eyeshadow, lipstick, and blush), face paint, battle markings, and camouflage.

Makeup is made up of multiple specialized texture layers baked into a [Decal](../../reference/engine/classes/Decal.md) object, and each texture layer contains a unique makeup component like the lips or eyes region. Players can purchase makeup as a set on the [Marketplace](https://www.roblox.com/catalog) and apply it as a complete cohesive look, or swap out individual makeup components for others that match their own avatar's style.



This guide covers authoring makeup assets in Studio. To let players create and purchase makeup directly within your experience at runtime, see [In-experience creation for makeup](../in-experience-creation-makeup.md).



<center>


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/MakeupIntro-FullFace.png)

Complete look



</center>

<GridContainer numColumns="3">
<center>


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/MakeupIntro-Eyes.png)

Eyes texture layer



</center>
<center>


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/MakeupIntro-Lips.png)

Lip texture layer



</center>
<center>


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/MakeupIntro-Face.png)

Face texture layer



</center>
</GridContainer>

This guide provides several [makeup templates](#resources) that you can use within your creation process, such as:

- Template textures that you can use in 2D editing software to author makeup.
- Template heads that you can use to view and test your makeup before export.
- Reference game you can use to import and test your makeup assets on characters with different skin tones and body types.

You can either use these templates as a pure reference to see how everything works, or you can use all of them at each step of the suggested creation process.

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Full-Render.png)
Reference template render


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Blender-Datamodel.png)
Reference template data model


</GridContainer>

## Makeup components

You can apply textures to three primary regions of the face: the eyes region, lips region, and face region. Each region has overlapping surfaces with other regions to allow for seamless, continuous looks between makeup components.

<GridContainer numColumns="3">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Eye-Region.png)
Eyes region


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Lips-Region.png)
Lips region


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Face-Region.png)
Face region


</GridContainer>

In addition, you can include eyebrows and eyelashes with your makeup creations. Eyebrows and eyelashes are [Model](../../reference/engine/classes/Model.md) objects that contain [MeshPart](../../reference/engine/classes/MeshPart.md) objects with skinning and caging data. This allows them to animate properly as the character's face changes expressions.

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Eye-Acc.png)
Eyebrow and eyelash mesh objects


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Eye-Accessory-Datamodel.png)
Eyebrow and eyelash data model


</GridContainer>

When you import your makeup creation from your favorite third-party modeling software into the [reference game](#reference-game), Studio automatically detects mesh names, then generates the necessary [Decal](../../reference/engine/classes/Decal.md) objects under the imported model. You can then quickly apply your makeup [Decal](../../reference/engine/classes/Decal.md) objects and accessories by dragging them from the imported reference head into a character's **Makeup** or **Accessories** folder.

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Imported-DataModel.png)
The imported model contains your makeup decals and face accessories


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Character-Folders.png)
Your makeup displays at runtime when you drag your makeup assets into the correct folders


</GridContainer>



Makeup assets that you create for the [Marketplace](https://www.roblox.com/catalog) can include up to 6 total [Decal](../../reference/engine/classes/Decal.md) objects, comprised of any combination of regions.



## Resources

The following are downloadable resources you can use within the creation process:

- See [Template textures](#template-textures) for image and project files you can use in 2D editing software like GIMP or Photoshop.
- See [Template heads](#template-heads) for required 3D models you can use to view and test your makeup assets.
- See [Reference game](#reference-game) to import and test your makeup assets into Studio



For resources that include two templates, in almost every case **it's recommended to use the mesh template** to create makeup because:

- It's easier and more intuitive to use because it mimics applying makeup in the real world.
- It contains a higher-fidelity mesh and UVs with minimal distortion.

Some creators prefer using the cage template because there is only one transfer when projecting the texture, while there are two transfers before projecting the texture for the mesh template. This can result in makeup transferring more accurately with less artifacts.





Be sure to review your options **before** starting to create makeup because you cannot start with one template, then transfer your makeup to the other.



### Template textures

When you are finished making changes to any of the following template texture images:

1. Export your new textures.

   <BaseAccordion>
   

   
Exporting from Photoshop

   

   

   



   

   The video presenter uses **File** > **Export** > **Layers to Files** to export each layer as its own `.png` file.
   


   

   </BaseAccordion>

   <BaseAccordion>
   

   
Exporting from Substance Painter

   

   

   


   

   </BaseAccordion>

   <BaseAccordion>
   

   
Exporting from Procreate

   

   


   To export textures from Procreate:

     1. Navigate to the **Layers** pane, then hide everything but your first makeup component layer, such as your eyes, lips, or face layer.

        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Procreate-ActiveLayer.jpg)

     1. With your makeup component layer active, navigate to the **Actions** menu > **Share** tab > **Share Textures - PNG** to save all of your makeup component's textures to a location on your device.

        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Procreate-ShareTextures.jpg)
        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Procreate-AllTextures.jpg)

     1. Delete all of the head, eyebrows, and eyelash textures.
        1. Open the location where you saved all of your makeup component's textures.
        1. Delete everything except for the following PBR textures:
           - `TransferTarget_FullHead_Mat-Color`
           - `TransferTarget_FullHead_Mat-Metallic`
           - `TransferTarget_FullHead_Mat-Roughness`
     1. Replace your makeup component's `TransferTarget_FullHead_Mat-Color` layer with a version that will export transparency in the output texture.
        1. Copy your active makeup component layer.
        1. Navigate to the **Gallery** > **Plus** icon > **Clipboard**. A new Procreate file displays with your makeup component layer.

           [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Procreate-Clipboard.png)

        1. In the **Layers** pane, disable the **Background color** layer. Your makeup component displays without a background.

           [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Procreate-HideBackground.png)

        1. With your makeup component layer active, navigate to the **Actions** menu > **Share** tab > **Share Image - PNG**.
        1. In the file browser, navigate to the location on your device with all of your makeup component's textures, then save/override the `TransferTarget_FullHead_Mat-Color` texture.
     1. Rename your makeup component's PBR textures appropriately so that you can easily reference each makeup component's PBR data when you reassign your textures in Blender or Maya. For example, if you are exporting texture maps for lips:
        - `Lips-Color`
        - `Lips-Metallic`
        - `Lips-Roughness`
     1. Repeat this process for every makeup component you want to import for your makeup look.

        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Procreate-Final.png)

   

   </BaseAccordion>

2. [Reassign the preset textures](reassign-textures.md) in a [template head](#template-heads) with your new textures.
3. [Import the reference head](import.md) with your new textures into Studio.



  

    

      

        <center>Photoshop / GIMP texture images</center>
        

          <center>
            [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Photoshop-Realistic-Mesh-Thumbnail.png)
          </center>
          <center>
            [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Photoshop-Realistic-Cage-Thumbnail.png)
          </center>
        

        

          A comprehensive `.zip` folder with realistic texture images for use in Photoshop or your preferred image editor.
        

      

      <CardActions style={{bottom: 0, width: '100%'}}>
      <Button href="../../assets/makeup/resources/Photoshop-Gimp-Realistic-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
      </CardActions>
      <CardActions style={{bottom: 0, width: '100%'}}>
      <Button href="../../assets/makeup/resources/Photoshop-Gimp-Realistic-Cage.zip" fullWidth size='small' color='secondary' variant='contained' style={{marginBottom:"4px;"}}>Cage Template</Button>
      </CardActions>
    

  


  

    

      

        <center>Substance Painter files</center>
        

          <center>
            [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Substance-Realistic-Mesh-Thumbnail.png)
          </center>
          <center>
            [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Substance-Realistic-Cage-Thumbnail.png)
          </center>
        

        

          A comprehensive `.zip` folder with realistic texture files for use in Substance Painter, an industry-standard PBR authoring software.
        

      

      <CardActions style={{bottom: 0, width: '100%'}}>
      <Button href="../../assets/makeup/resources/SubstancePainter-Realistic-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
      </CardActions>
      <CardActions style={{bottom: 0, width: '100%'}}>
      <Button href="../../assets/makeup/resources/SubstancePainter-Realistic-Cage.zip" fullWidth size='small' color='secondary' variant='contained' style={{marginBottom:"4px;"}}>Cage Template</Button>
      </CardActions>
    

  


  

    

      

        <center>Procreate texture images</center>
        

          <center>
            [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Procreate-Realistic-Mesh-Thumbnail.png)
          </center>
          <center>
            [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Procreate-Realistic-Cage-Thumbnail.png)
          </center>
        

        

          A comprehensive `.zip` folder with realistic texture images for use in Procreate.
        

      

      <CardActions style={{bottom: 0, width: '100%'}}>
      <Button href="../../assets/makeup/resources/Procreate-Realistic-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
      </CardActions>
      <CardActions style={{bottom: 0, width: '100%'}}>
      <Button href="../../assets/makeup/resources/Procreate-Realistic-Cage.zip" fullWidth size='small' color='secondary' variant='contained' style={{marginBottom:"4px;"}}>Cage Template</Button>
      </CardActions>
    

  


  

    

      

        <center>Photoshop / GIMP texture images</center>
        

          <center>
            [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Photoshop-Blocky-Mesh-Thumbnail.png)
          </center>
        

        

          A comprehensive `.zip` folder with blocky texture images for use in Photoshop or your preferred image editor.
        

      

      <CardActions style={{bottom: 0, width: '100%'}}>
      <Button href="../../assets/makeup/resources/Photoshop-Gimp-Blocky-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
      </CardActions>
    

  


  

    

      

        <center>Substance Painter files</center>
        

          <center>
            [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Substance-Blocky-Mesh-Thumbnail.png)
          </center>
        

        

          A comprehensive `.zip` folder with blocky texture files for use in Substance Painter, an industry-standard PBR authoring software.
        

      

      <CardActions style={{bottom: 0, width: '100%'}}>
      <Button href="../../assets/makeup/resources/SubstancePainter-Blocky-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
      </CardActions>
    

  


  

    

      

        <center>Procreate texture images</center>
        

          <center>
            [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Procreate-Blocky-Mesh-Thumbnail.png)
          </center>
        

        

          A comprehensive `.zip` folder with blocky texture images for use in Procreate.
        

      

      <CardActions style={{bottom: 0, width: '100%'}}>
      <Button href="../../assets/makeup/resources/Procreate-Blocky-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
      </CardActions>
    

  




### Template heads

Each template head includes:

- Target head mesh object or head cage mesh object
- Eye, lip, and multiple face region mesh objects, fully linked to reference PBR textures
- Eyebrows and eyelash mesh objects



The Blender and Maya templates also include a facial region reference `.png` file that you can use to reference how your makeup assets fit into the eye, lips, and face/cheek regions.





  

    

      

<center>Blender template reference files</center>


<center> [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Blender-Realistic-Mesh-Thumbnail.png) </center>
<center> [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Blender-Realistic-Cage-Thumbnail.png) </center>




A comprehensive `.zip` folder of Blender assets, including multiple realistic reference heads pre-configured for testing in the Makeup test place or for authoring your own makeup.





<CardActions style={{bottom: 0, width: '100%'}}>
<Button href="../../assets/makeup/resources/Blender-Realistic-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
</CardActions>

<CardActions style={{bottom: 0, width: '100%'}}>
<Button href="../../assets/makeup/resources/Blender-Realistic-Cage.zip" fullWidth size='small' color='secondary' variant='contained' style={{marginBottom:"4px;"}}>Cage Template</Button>
</CardActions>






  

    

      


<center>Maya template reference files</center>


<center> [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Maya-Realistic-Mesh-Thumbnail.png) </center>
<center> [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Maya-Realistic-Cage-Thumbnail.png) </center>




A comprehensive `.zip` folder of Maya assets, including multiple realistic reference heads pre-configured for testing in the Makeup test place or for authoring your own makeup.





<CardActions style={{bottom: 0, width: '100%'}}>
<Button href="../../assets/makeup/resources/Maya-Realistic-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
</CardActions>

<CardActions style={{bottom: 0, width: '100%'}}>
<Button href="../../assets/makeup/resources/Maya-Realistic-Cage.zip" fullWidth size='small' color='secondary' variant='contained' style={{marginBottom:"4px;"}}>Cage Template</Button>
</CardActions>






  

    

      


<center>FBX / GLTF template reference files</center>


<center> [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Fbx-Realistic-Mesh-Thumbnail.png) </center>
<center> [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Fbx-Realistic-Cage-Thumbnail.png) </center>




A comprehensive `.zip` folder of `.fbx` and `.gltf` assets, including realistic heads with various example makeup looks that are ready to be implemented into Studio for testing purposes.





<CardActions style={{bottom: 0, width: '100%'}}>
<Button href="../../assets/makeup/resources/FBX-GLTF-Realistic-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
</CardActions>

<CardActions style={{bottom: 0, width: '100%'}}>
<Button href="../../assets/makeup/resources/FBX-GLTF-Realistic-Cage.zip" fullWidth size='small' color='secondary' variant='contained' style={{marginBottom:"4px;"}}>Cage Template</Button>
</CardActions>













  

    

      

<center>Blender template reference files</center>


<center> [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Blender-Blocky-Mesh-Thumbnail.png) </center>




A comprehensive `.zip` folder of Blender assets, including multiple blocky reference heads pre-configured for testing in the Makeup test place or for authoring your own makeup.





<CardActions style={{bottom: 0, width: '100%'}}>
<Button href="../../assets/makeup/resources/Blender-Blocky-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
</CardActions>






  

    

      


<center>Maya template reference files</center>


<center> [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Maya-Blocky-Mesh-Thumbnail.png) </center>




A comprehensive `.zip` folder of Maya assets, including multiple blocky reference heads pre-configured for testing in the Makeup test place or for authoring your own makeup.





<CardActions style={{bottom: 0, width: '100%'}}>
<Button href="../../assets/makeup/resources/Maya-Blocky-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
</CardActions>






  

    

      


<center>FBX / GLTF template reference files</center>


<center> [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Fbx-Blocky-Mesh-Thumbnail.png) </center>




A comprehensive `.zip` folder of `.fbx` and `.gltf` assets, including blocky heads with various example makeup looks that are ready to be implemented into Studio for testing purposes.





<CardActions style={{bottom: 0, width: '100%'}}>
<Button href="../../assets/makeup/resources/FBX-GLTF-Blocky-Mesh.zip" fullWidth size='large' color='primary' variant='contained' style={{marginBottom:"4px;"}}>Mesh Template</Button>
</CardActions>









### Reference game



  

    

      

        <center>Reference place file (download)</center>
        

          <center>
            [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Experience-Thumbnail.png)
          </center>
        

        

          At this time, you can only test makeup on the downloadable placefile.
          

          In Github, select the download icon on the right-side to download the <code>MakeupBeta.zip</code> file.
        

      

      <CardActions style={{ width: '100%' }}>
        <Button
          href="https://github.com/Roblox/avatar/blob/main/Makeup/MakeupBeta.zip"
          fullWidth
          size="large"
          color="primary"
          variant="contained"
          style={{ marginBottom: '4px' }}
        >
          Github link
        </Button>
      </CardActions>
    

  





## Creation process



This process assumes that you are proficient in 3D modeling software, such as Blender or Maya, and that you understand how to update, replace, export, save, and alter materials within your modeling tool and any additional texturing software or plugins.



<GridContainer numColumns="3">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Creation-Steps-1.png)
Download the 3D reference template head and texture templates applicable to your workflow.


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Creation-Steps-2.png)
Modify the texture images in the tools of your choice.


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Creation-Steps-3.png)
In Blender or Maya, replace the textures in the template with your new textures and export. 


</GridContainer>

While you can easily swap [Decal](../../reference/engine/classes/Decal.md) objects in Studio to make a quick change to a character's makeup, the following instruction is best practice for implementing PBR-based textures into Roblox makeup at scale. This process requires:

- The [Makeup test place and template files](#resources)
- A 3D modeling tool such as [Blender](https://www.blender.org) or [Maya](https://www.autodesk.com/products/maya/overview)
- Any PBR texturing software, such as [Substance Painter](https://www.adobe.com/products/substance3d/apps/painter.html), [Materialize](http://boundingboxsoftware.com/materialize/index.php), or plugins like [Ucupaint](https://extensions.blender.org/add-ons/ucupaint/) (Blender).

As always with 3D art and creation workflows, there are many ways to achieve a specific goal, and the makeup and PBR publishing flow is no exception. It's recommended to try the workflow in this guide first, then adjust as necessary for your own creation requirements:

1. Download a [reference template head](#resources) and open it in the general modeling software of your choice.
2. Using your texturing tools or image editing software, modify the texture images associated with the different regions: `TransferTexture_Eyes`, `TransferTexture_Face`, or `TransferTexture_Lips`.
3. When you've created your new texture images, use Blender or Maya to reassign the existing file textures in the template. For more information, see [Reassign textures](reassign-textures.md).
4. Review [Face caging best practices](../dynamic-heads/caging-best-practices.md) for guidance on how to adjust face cages so that your makeup displays correctly for your use case.
5. Export the entire template file as a `.fbx` or `.gltf`. All 3D modeling [export requirements](../../art/modeling/export-requirements.md) apply, but there are a few makeup-specific settings you must configure:

   - If you are using Blender,
     1. In the export file browser window, navigate to the **Include** section, then enable the **Custom Properties** toggle for makeup UV data transfer purposes.
     1. In the **Armature** section, enable **Only Deform Bones** to ensure your export file includes skinning data for eyebrows and eyelashes.

       
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Blender-MakeupExport.png)
All necessary Blender export settings for makeup



   - If you are using Maya, in the export file browser window, navigate to the **Deformed Models** section, then enable the **Skins** toggle to ensure your export file includes skinning data for eyebrows and eyelashes.

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Maya-MakeupExport.png)  

6. [Import](import.md) the template file into Studio. Studio automatically detects your mesh object names and associated textures, and generates `Decal` objects.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Imported-DataModel.png)
  
7. Apply any makeup decals or eyebrow and eyelash accessories to characters in the test place by dropping makeup assets in the appropriate character's `Makeup` or `Accessories` folder.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Character-Folders.png)

8. Click the **Play** button, then navigate to the character with new makeup assets to preview.

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
