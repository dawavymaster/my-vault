---
title: Convert — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/creating/converting.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/converting.md
license: CC-BY-4.0 prose; MIT code samples
---

# Convert

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/converting.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

With the [Model](../../../reference/engine/classes/Model.md) in your project, the last step in the process of clothing creation requires you to convert this object to a standard [Accessory](../../../reference/engine/classes/Accessory.md) that avatars can equip. Using the [Accessory Fitting Tool](../../../avatar/accessory-fitting-tool.md) (AFT), convert the model object to a [Accessory](../../../reference/engine/classes/Accessory.md) that you can then use in your game or publish to the Marketplace.

To generate the accessory object:

1. In the **Avatar** tab, click **Accessory** to open the AFT. The **Accessory Fitting Tool** panel displays.
1. In the panel:

   1. Select the **Part** field, then in the **Explorer** window, select the layered accessory [MeshPart](../../../reference/engine/classes/MeshPart.md) object.
   1. Back in the panel, click the **Next** button. The **Asset Type** page displays.

1. In the **Asset Type** page:

   1. Set asset type to **Clothing**, then use the dropdown menu to select the clothing type. This tutorial sets it to **Shirt**.
   1. Click the **Next** button. A preview panel displays with a default character wearing your layered accessory.

1. Test out various sample characters, clothing, and animations. If necessary, make minor cage adjustments using the editing features, or larger cage changes back in your third-party modeling software. For more information on this process, see [Accessory Fitting Tool - Test accessories](../../../avatar/accessory-fitting-tool.md#test-accessories).
1. After previewing your asset, click the **Generate MeshPart Accessory** button. Your 3D model populates in your project as an [Accessory](../../../reference/engine/classes/Accessory.md) object.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Exporting-Clothing-in-Studio-Highlight.png)
    
Clothing accessory in viewport

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Exporting-Accessory-Explorer.png)
    
Clothing accessory in Explorer

  

</GridContainer>



Congratulations, you've completed the layered accessory tutorial. With your new [Accessory](../../../reference/engine/classes/Accessory.md), you can perform any of the following:

- [Upload the accessory](../creating-rigid/publishing.md) to the Marketplace.
- Use the accessory in your current game by equipping it to character models with a [`HumanoidDescription`](../../../characters/appearance.md#manually-modify-appearance), or by dragging and dropping the accessory under the appropriate character [Model](../../../reference/engine/classes/Model.md) object.
- Save the accessory to your [Toolbox](../../../projects/assets/toolbox.md) to share or use within any of your games.

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
