---
title: Sculpt detail — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/creating/sculpting.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/sculpting.md
license: CC-BY-4.0 prose; MIT code samples
---

# Sculpt detail

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/sculpting.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

After scaling and positioning your t-shirt mesh, begin applying sculpting detail to add cloth and fabric details. While there are many ways to sculpt an object in Blender, this tutorial primarily uses the **Elastic Deform**, **Inflate**, and **Clothing** tools to make your mesh look more like a realistic t-shirt.

<center>
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Modeling-Complete-2.png)
    
Clothing mesh after sculpting details

  

</center>

To add clothing details:

1. With **LongSleeve** active, switch to **Sculpt** mode.
1. In the top right corner of the viewport:
   1. Disable **Wireframe** mode.
   1. Enable **X-Axis symmetry** to perform symmetrical edits.
1. Select the **Elastic Deform** tool at `.5` strength to stretch parts of vertices to completely cover the mannequin.

   1. Use <kbd>F</kbd> to change the radius of the brush.
   1. Hide the mannequin to access hard-to-reach areas.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Modeling_05.mp4)


1. Select the **Cloth** tool, then:
   1. Disable **X-Axis symmetry**. The **Cloth** tool can produce unexpected results with symmetry enabled.
   1. Click and drag on your mesh to add a cloth-like surface to your mesh. Adjust the settings to change the strength of the deformations.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Modeling_06.mp4)


1. Using the **Elastic Deform**, **Inflate**, and **Cloth** tools, make the final adjustments to your mesh so that it sits on top of the mannequin with the final desired shape.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Modeling_07.mp4)

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
