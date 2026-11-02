---
title: Publish bodies with eyelashes and eyebrows — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/publish-eyebrows-eyelashes.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/publish-eyebrows-eyelashes.md
license: CC-BY-4.0 prose; MIT code samples
---

# Publish bodies with eyelashes and eyebrows

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/publish-eyebrows-eyelashes.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Eyelashes and eyebrows are cosmetics that can help emphasize facial features and create a unique way of customizing a character. Similar to clothing, eyelashes and eyebrows are [3D layered accessories](../../avatar/layered-accessories/index.md) that can stretch and fit over different face shapes and can deform and stretch with character face animations.

<GridContainer numColumns="3">


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Nature-Girl-No-Accessories.png)

Character body without eyelashes and eyebrows





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Nature-Girl-With-Face-Accessories.png)

Character body with eyelashes and eyebrows





[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Eyebrows-Eyelashes-Only.png)

Standalone eyelashes and eyebrows



</GridContainer>

When publishing eyelashes and eyebrows, you must parent these [Accessory](../../reference/engine/classes/Accessory.md) objects under the avatar character's [Model](../../reference/engine/classes/Model.md) prior to uploading the character `Model` to the Marketplace. These `Accessory` face objects must adhere to Roblox's accessory requirements and include layered components such as caging, rigging, and skinning components. For an overview on creating your own eyelashes and eyebrows, see [Create face accessories](../characters/facial-animation/create-face-accessories.md). Eyebrows and eyelashes must use [Automatic Skinning Transfer](../../avatar/automatic-skinning-transfer.md) with the `RBX_Leader` and `RBX_Follower` special joints to be published on the marketplace.



At this time, you can only bundle **eyelashes**, **eyebrows**, and **hair** with your body on Marketplace upload. Other facial accessories, such as horns, makeup, glitter, or other cosmetics are not acceptable. See [Marketplace policy](../../marketplace/marketplace-policy.md) for specific information on allowable cosmetics and other policy regulations and guidelines.



## Configure eyelash and eyebrow accessories

Use the following steps to import your face accessory and body assets into Studio. After converting the eyelashes and eyebrows to `Accessory` objects, parent the `Accessory` objects within the character `Model` before uploading the character to the Marketplace.

You can download reference `.fbx` models of [eyelashes](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/reference-files/Eyelashes.fbx), [eyebrows](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/reference-files/Eyebrows.fbx), and an [avatar body](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/reference-files/AnimeFemale-Studio-Ready.fbx) to follow along this process.

1. In the [Importer](../../studio/importer.md), import the `.fbx` files of your face accessory and body. The eyelashes, eyebrows, and body each populate in your Workspace as a `Model`.
   1. If you are using the reference body, set **Rig General** > **Rig Type** to **Rthro**.
2. Use the [Accessory Fitting Tool](../../avatar/accessory-fitting-tool.md) and select the **Eyelash** or **Eyebrow** model and click **Next**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/AFT-Eyebrows-Example.png)

3. Select the appropriate **Accessory** > **Eyelash** or **Accessory** > **Eyebrow** asset type and click **Next**.
4. <Chip label="OPTIONAL" size="small" variant="outlined" /> Preview the fit of your face accessory.
   1. If the face accessory was modeled on a specific character body, you may want to import that character body into Studio and use it as a mannequin in the fitting tool's preview. See [Accessory Fitting Tool](../../avatar/accessory-fitting-tool.md) for more information on adding custom characters.
   2. If using the provided reference body, you can continue to step 5.
5. Click **Generate MeshPart Accessory** to create your MeshPart.
6. **Repeat steps 2-5** for the other face accessory.
7. In the Outliner, **drag and drop** the face `Accessory` objects within the character `Model` instance. The accessories automatically equip and attach to the correct areas of your avatar character.

   <GridContainer numColumns="2">
   

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Anime-Girl-Eyebrows-Example.png)
   
Workspace preview of body with face accessories

   

   

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/Face-Accessory-Hierarchy.png)
   
Outliner hierarchy

   

   </GridContainer>

8. If required, rename the accessory objects to `EyelashAccessory` or `EyebrowAccessory` accordingly.

9. Once you are ready to upload the avatar model with your face accessories, see [Upload an asset](../../marketplace/publish-to-marketplace.md#upload-an-asset) for instructions on uploading and publishing your avatar body with eyelashes and eyebrows to the Marketplace.

Related: [Subject index](../../../Indexes/art.md) · [Reference home](../../../INDEX.md)
