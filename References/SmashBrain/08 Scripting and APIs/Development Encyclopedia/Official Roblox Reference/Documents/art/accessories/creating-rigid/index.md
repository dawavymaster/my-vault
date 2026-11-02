---
title: Create your first rigid accessory — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/creating-rigid/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating-rigid/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Create your first rigid accessory

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating-rigid/index.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Rigid accessories** are 3D objects that attach to attachment points around an avatar character's body. When users purchase rigid accessories on the [Marketplace](https://www.roblox.com/catalog), such as props, weapons, and hats, they can adjust the position and rotation of the item away from the attachment point according to their avatar's body type.

This tutorial covers the basics of how to create a simple 3D model in Blender, import it into Studio, then convert it into a Marketplace-ready [Accessory](../../../reference/engine/classes/Accessory.md) object that you can sell, save to your toolbox, or use within your games as a rigid accessory.



Creating, building, and sharing on Roblox is free. However, the last step of listing your item on the Marketplace requires a Roblox Plus or Premium account, an upload fee, and a publishing advance. For more information, see [Marketplace policies](../../../marketplace/marketplace-policy.md#creator-requirements).



<GridContainer numColumns="2">


    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating-rigid/Chest-Blender.png)


  3D mesh object created in Blender






    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating-rigid/Chest-Studio.png)


  Mesh object equipped as an [Accessory](../../../reference/engine/classes/Accessory.md) in Studio




</GridContainer>



While this content covers the Blender workflow with a provided reference example, you can apply the same concepts to other third-party modeling applications and custom assets.

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
