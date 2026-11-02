---
title: Import character bodies — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/character-bodies/import.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/import.md
license: CC-BY-4.0 prose; MIT code samples
---

# Import character bodies

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/import.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Studio's Importer lets you import 3D assets into your projects, such as avatar clothing, accessories, and character bodies. The following instructions detail how to import a character body `.fbx` or `.gltf` file into Studio as a `Model` object that you can use in your games, upload to the Marketplace, or share with other creators.



If your `.fbx` or `.gltf` file is a single mesh, you can use the [Avatar Setup](../../avatar-setup/index.md) tool to automatically partition the mesh into the appropriate 15 body parts necessary for an avatar character body.



While the Importer provides object previews and error-checking to ensure that your creation meets Roblox's [general 3D requirements](../../art/modeling/specifications.md), it's important to ensure that your character model also meets Roblox's [character body specifications](specifications.md) to use or sell this asset as an avatar-ready character model, otherwise you can encounter errors at different points in the workflow.

To import your asset as a character body model:

1. In the **Home** tab, click the **Import** button to open the 3D Importer. A file browser opens.
1. Select your rigged character's `.fbx` or `.gltf` file. The 3D Importer loads a preview of the character model.

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Avatar-3D-Importer.png)

   - If textures don't load for your asset, you can manually import your textures later.
   - For additional information on import settings and troubleshooting, see [Importer](../../studio/importer.md).

1. In the **Rig General** section,
   1. <Chip label="OPTIONAL" size="small" variant="outlined" /> If you are importing an [advanced R15 rig](specifications.md#advanced-r15-rigs), set **Rig Type** to **Custom Humanoid**.
   1. Set **Rig Scale** to the appropriate [Body Scale](specifications.md#body-scale) of your character.
   1. Set **Constraint Type** to **Joint Upgrade**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Rig-General.png)

1. Select **Import**. The asset populates in your workspace as a [Model](../../reference/engine/classes/Model.md) with the appropriate textures applied as a [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) or [MeshPart.TextureID](../../reference/engine/classes/MeshPart.md).

   <GridContainer numColumns="2">
   

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Avatar-Studio-Example.png)
   

   

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Avatar-Data-Model.png)
   

   </GridContainer>

<BaseAccordion>

Textures didn't load correctly?



If your textures didn't load correctly, you can import them manually using the [Asset Manager](../../projects/assets/manager.md):

1. In the **Asset Manager**, click the **Import** button. If you are unable to access the Asset Manager, save and publish your game first.
1. Upload your image files.
1. After moderation clears your images, select the [MeshPart](../../reference/engine/classes/MeshPart.md) parented within your imported [Model](../../reference/engine/classes/Model.md).
1. If you are using a single basic texture, set the [MeshPart.TextureID](../../reference/engine/classes/MeshPart.md) property to your uploaded texture image.
1. If you are using PBR textures:

   1. Add a [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) child to your [MeshPart](../../reference/engine/classes/MeshPart.md).

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Avatar-Surface-Appearance.png)

   1. In the [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) properties, click each property value and assign the appropriate texture image from the asset dropdown:

      1. Set the **ColorMap** to the **\_ALB** texture image.
      1. Set the **MetalnessMap** to the **\_MTL** texture image.
      1. Set the **NormalMap** to the **\_NOR** texture image.
      1. Set the **RoughnessMap** to the **\_RGH** texture image.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Avatar-Roughness-Map.png)



</BaseAccordion>



With this new character [Model](../../reference/engine/classes/Model.md), you can perform any of the following:

- If your character includes an [advanced R15 rig](specifications.md#advanced-r15-rigs), add [HumanoidRigDescription](../../reference/engine/classes/HumanoidRigDescription.md) and/or [DigitsRigDescription](../../reference/engine/classes/DigitsRigDescription.md) objects for Marketplace and animation requirements. You may need to use the [Adaptive Animation](../../characters/adaptive-animation.md) plugin to remap your joints and set a baseline t-pose reference to better support your animations.
- Begin the process of [uploading and publishing](../../marketplace/publish-to-marketplace.md#upload-an-asset) the character model to the Marketplace. This involves some additional validation and moderation steps.
- Use the model in your current game and modify the model's appearance with [HumanoidDescription](../../characters/appearance.md#manually-modify-appearance).

  - Playtest as the character by renaming the [Model](../../reference/engine/classes/Model.md) to `StarterCharacter` and moving the [Model](../../reference/engine/classes/Model.md) to the [StarterPlayer](../../reference/engine/classes/StarterPlayer.md) folder in the **Explorer** before play testing.

- Save the model to your [Toolbox](../../projects/assets/toolbox.md) or make it public on the [Creator Store](../../production/creator-store.md) to use within any of your games or share with other creators.



Character creation is a complex process that requires lots of testing and iteration. For information on importing your character model into a test place and verifying your avatar and related components, see [Test character bodies](test.md).

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
