---
title: Texturing setup — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/characters/creating/texturing-setup.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/texturing-setup.md
license: CC-BY-4.0 prose; MIT code samples
---

# Texturing setup

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/texturing-setup.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Texturing** is the process of customizing the color, tone, and shading of your model's surface. Custom meshes and models use a 2D image, known as a texture map, to project various surface appearance elements onto your 3D object.

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Pre-Texturing.png)  
Model after custom sculpting



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Post-Texturing.png)
Model after texturing


</GridContainer>

Each template comes with a color texture map, which you can alter and modify using Blender's texture editing tools. Since most Roblox avatars can take advantage of custom skin tones, it's important to understand how to [preview custom skin tones](blender-configurations.md#preview-skin-tones) in Blender to verify how your final asset will look in a Roblox game.

For the purpose of demonstrating the basic texturing process, this tutorial goes over basic texture painting setup, applies a completely opaque texture over parts of the character eyes, and partially opaque details over the face. You can apply these same techniques to other parts of your character geometry.



When texturing parts of your character model's body, ensure that your character model includes a modesty layer over sensitive regions. For more information, see [Marketplace policy - Modesty layers](../../../marketplace/marketplace-policy.md#modesty-layers).



## Texture settings

If you're using a Blender downloadable template, it's important to keep in mind that Blender requires you to **manually** save your textures in the Texture Paint tab's 2D view window. If you just save your `.blend` project file, your textures do **_not_** save with it. This can cause you to lose hours of work if you don't periodically save your progress as you go.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Blender-Save-Image.png)

Blender 5.2 and later versions offer a texture setting to override this behavior:

1. In the topbar, navigate to **Edit** > **Preferences**. The **Preferences** window displays.
1. In the vertical navigation, select the **Save & Load** tab.
1. In the **Blend Files** section, set **Save Modified Images** to **Always Save**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Blender-Always-Save-Setting.png)

## Set texture resolution

Roblox Studio supports a texture resolution of **1024 x 1024** for albedo texture maps. When using applications like Blender or Maya to texture paint directly on a model, extremely fine details may not paint as expected due to the resolution and level of detail of the painting.

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texture-Resolution-A.png)  
Texture painting at 1024 x 1024 resolution



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texture-Resolution-B.png)
Texture painting at 2048 x 2048 resolution


</GridContainer>

When adding fine details to your texture, increase the image resolution of your texture map temporarily to **2048 x 2048** or **4096 x 4096**. After completing your texturing, change the image resolution back to **1024 x 1024** to bake in the changes.

To change your texture image resolution:

1. In the **Layout** tab, select the `Head_Geo`.
1. Switch to the **Texture Paint** tab, then in the 2D view window, select **Image** > **Resize**.
1. Set the texture size:
   - Use **2048** or **4096** for a higher resolution when creating detailed texture work.
   - Use **1024** for the default Roblox-supported resolution.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing_09.mp4)

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
