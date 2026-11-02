---
title: Create your first layered accessory — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/creating/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Create your first layered accessory

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/index.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Layered accessories**, often referred to as **layered clothing**, are 3D objects that stretch and fit on an avatar character's body according to their rigging armature and cage meshes. When users purchase layered accessories on the [Marketplace](https://www.roblox.com/catalog), such as jackets, dresses, and cardigans, they expect it to move with the character's animations and layer appropriately on top of existing clothing the character is wearing.

This tutorial covers the basics of how to create a simple 3D model t-shirt in Blender using downloadable project templates with all [components required for layered accessories](../../../avatar/layered-accessories/index.md#layered-accessory-components), import it into Studio, then convert it into a Marketplace-ready [Accessory](../../../reference/engine/classes/Accessory.md) object that you can sell, save to your toolbox, or use within your games as a layered accessory.



Creating, building, and sharing on Roblox is free. However, the last step of listing your item on the Marketplace requires a Roblox Plus or Premium account, an upload fee, and a publishing advance. For more information, see [Marketplace policies](../../../marketplace/marketplace-policy.md#creator-requirements).



<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Modeling-Mannequin-Start.png)
    
Provided Blender mannequin template

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Example-Product.png)
    
Final Studio-ready clothing asset

  

</GridContainer>

This tutorial is intended for creators with moderate Blender experience and uses the following processes to create a clothing item:

1. Modeling basic clothing using an existing mannequin shape.
2. Texturing your mesh to change its surface appearance and color.
3. Caging your clothing mesh using Roblox's template cages.
4. Rigging your clothing mesh using Roblox's armature templates.
5. Exporting your asset from Blender.
6. Importing and converting the model to an accessory in Studio.



While this content and the provided examples cover the Blender workflow and tools, you can apply the same concepts to other third-party modeling applications.

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
