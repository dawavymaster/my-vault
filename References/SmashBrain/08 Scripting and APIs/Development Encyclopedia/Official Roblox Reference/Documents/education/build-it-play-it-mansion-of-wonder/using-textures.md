---
title: Use textures — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-mansion-of-wonder/using-textures.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-mansion-of-wonder/using-textures.md
license: CC-BY-4.0 prose; MIT code samples
---

# Use textures

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-mansion-of-wonder/using-textures.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Every particle created by a particle emitter, such as white sparks or fire, is actually a picture. In Roblox Studio, these pictures are called **textures**, which can be any 2D visual, like a symbol or even something you've drawn.

For example, notice in the video below how a single texture is changed and repeated to create an effect.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/particle-texture-example.mp4)


## Change the blast texture

1. A starter pack of textures has been provided. Pick one you want to use for your blast and **copy** the **number** beneath its image below.

   

   These textures are used for both your blast and explosion. Before moving on, take a moment to think of you want different textures or the same.
   


   <GridContainer numColumns="3">
     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/star-1.png)
       
5860841663

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/swirl.png)
       
5857851812

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/heart.png)
       
5857851618

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/circle.png)
       
6711256324

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/smoke.png)
       
5833235272

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/star-2.png)
       
6772783963

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/spark.png)
       
5833323391

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/circle-2.png)
       
5857892330

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/scratch.png)
       
5857892405

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/trace.png)
       
5857931724

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/triangle.png)
       
5857851618

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/star-3.png)
       
5860841737

     

   </GridContainer>

2. Make sure the emitter is selected, then in the **Properties** window, find the **Texture** property.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/show-texture-property.png)

   


   If you can't see the properties shown in the picture above, you may need to reselect the emitter. To do so, in the Explorer search bar, type BlastParticles and then select the BlastParticles emitter.

   


3. Click in the **Texture** row to highlight the text. Press <kbd>Ctrl</kbd><kbd>V</kbd> (<kbd>⌘</kbd><kbd>V</kbd>) to paste in the previously copied ID and then press Enter. Your particle emitter now emits particles that look like your texture.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/paste-texture.png)

   For example, if you use the `5833323391` texture, your particles will look like the example below.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-mansion-of-wonder/using-textures/texture-changed.png)

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
