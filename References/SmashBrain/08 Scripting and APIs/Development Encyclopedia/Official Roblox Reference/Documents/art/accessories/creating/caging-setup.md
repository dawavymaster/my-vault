---
title: Caging setup — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/creating/caging-setup.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/caging-setup.md
license: CC-BY-4.0 prose; MIT code samples
---

# Caging setup

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/caging-setup.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Caging** is the process of setting the clothing's interior and exterior surfaces, referred to as the inner and outer cages respectively. This enables your clothing to layer over existing clothing and character bodies, and additional clothes to layer on top.

Since the t-shirt in this tutorial was created using the cage templates as a mannequin, there is no need to adjust the inner cage where your clothing asset already fits over. **Only the outer cage needs to be adjusted** to fit over the new clothing item.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Texturing-Complete.png)
    
Clothing and cage meshes before caging

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Caging-Complete.png)
    
Outer cage mesh after caging process

  

</GridContainer>

The next two caging sections cover the following processes:

1. Setting up your project by isolating the outer cage and the t-shirt mesh in your project.
1. Modifying the outer cage to wrap over the clothing mesh using sculpting tools.

To set up your project:

1. Switch to **Object** mode.
1. In the Outliner:
   1. Hide the armature.
   1. Unhide **LongSleeve_OuterCage**.
   1. Set **LongSleeve** to unselectable to prevent accidental edits to the t-shirt mesh.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Caging-Outliner-Setup.png)

1. With **LongSleeve_OuterCage** active, navigate to the **Object Properties** tab in the Properties Editor, then enable **Wireframe**. This helps easily visualize and access the mesh.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Caging-Outer-Cage-Properties.png)

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Caging_01.mp4)

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
