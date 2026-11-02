---
title: Modify outer cage — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/creating/modify-cage.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/modify-cage.md
license: CC-BY-4.0 prose; MIT code samples
---

# Modify outer cage

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/modify-cage.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

With your project environment set, you can now adjust your outer cage using sculpting and editing tools. Set your outer cage as close as possible to your t-shirt mesh to ensure the best deformation and layering effects.



**Do not delete any vertices or faces of the provided cages.** Destructive modification of the cages can cause import issues and prevent the clothing from importing and displaying as expected.



To modify your outer cage:

1. With **LongSleeve_OuterCage** still active, switch to **Sculpt** mode.
1. In the top right corner of the viewport, enable **X-Axis symmetry** to perform symmetrical edits.
1. Select the **Inflate** tool, then press <kbd>F</kbd> to adjust the radius of the brush.
1. Starting with one side, expand the outer cage to fit precisely over the mesh
1. After expanding the cage mesh over a majority of the mesh, disable **X-Axis symmetry** and address individual spots. Keep the following in mind:
   - Your outer cage should always cover your clothing mesh.
   - Your outer cage should be as close to the clothing mesh as possible to ensure accurate layering.
   - For small angular areas, like the armpit, you may need to switch back to **Edit Mode** and grab the individual vertices to avoid crowding your cage mesh vertices.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Caging_02.mp4)


1. Perform additional passes in **Edit** mode with wireframe enabled to ensure your outer cage vertices fit as closely as possible. A tight fit ensures that your clothing item layers as accurately as possible.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Caging_03.mp4)




You've completed the caging section of this tutorial. If desired, download a [reference sample](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/reference-files/checkpoint/4_LongSleeve-Caging-Complete.blend) of this project for comparison before exporting your project and bringing it into Studio.

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
