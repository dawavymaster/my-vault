---
title: Edge padding and mip bleeding
tags: [research, claude-campaign, track-o, texturing, uv, padding, baking]
date: 2026-10-25
---
# Edge padding and mip bleeding

## Purpose
Stop coloured seams appearing on props at distance, a defect caused by texture filtering, not by modelling.

## Mechanism
When a texture is shown smaller than its full size, the GPU samples smaller pre-filtered copies (mipmaps), averaging neighbouring pixels. Pixels just outside a UV island (the gutter) start to mix into the island's edge. If the gutter is black or a different colour, a dark or coloured line appears along every seam at distance. The same happens between neighbouring islands of different colours.

The fix is **edge padding** (also called dilation): extend each island's edge colours outward into the gutter, and leave enough gutter. Polycount's minimums:
| Texture | Padding |
|---|---|
| 256 | 2 px |
| 512 | 4 px |
| 1024 | 8 px |
| 2048 | 16 px |

Gutter width between islands should be about twice the padding. Best of all, flood the whole empty area with dilated or similar colour. Bakers have padding settings (Blender's bake has a Margin setting in pixels), and painting apps have dilate filters.

Roblox textures are streamed and downscaled on weaker devices, so a 1024 map may be shown at 256 on a phone: effectively a deep mip level. Padding matters more on Roblox than in the source app.

## Application to Smash Universe
- Bake with a margin of at least the table value, and preferably "extend" mode, in every Blender bake ([Normal and AO baking in Blender](40%20Normal%20and%20AO%20baking%20in%20Blender.md)).
- When packing islands in Blender, use `pack_islands(margin=...)`; for 512 maps a margin of about 0.008 to 0.01 UV units gives 4 to 5 px.
- Figma-made textures (emblems, painted maps) need dilation too: fill backgrounds with the dominant edge colour, not transparency or black.
- Palette atlases: keep UVs well inside each colour cell (several pixels from cell borders) so mips never mix neighbouring swatches ([Palette atlas texturing](37%20Palette%20atlas%20texturing.md)).
- Classic clothing templates (Shirt/Pants) have their own seams at R6 face edges; Track E covers seam continuity there ([Seam continuity across template faces](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/16%20Seam%20continuity%20across%20template%20faces.md)).

## Failure checklist
- [ ] Black gutters in a baked map.
- [ ] Islands packed edge to edge.
- [ ] A palette swatch UV placed on a cell border.
- [ ] Only checked the texture at full size.
- [ ] Transparent background in a painted map used with Overlay alpha (shows MeshPart colour at seams).

## Sources
- [community wiki] Polycount, Edge padding, http://wiki.polycount.com/wiki/Edge_padding. Read in full: causes, minimum table, gutter width, tools.
- [community wiki] Polycount, Texture Baking (padding in the workflow), http://wiki.polycount.com/wiki/Texture_Baking. Read.
- [official] Roblox, Textures and decals (texture streaming lowers resolution), https://create.roblox.com/docs/parts/textures-decals. Read.
- [official] Blender API, `bpy.ops.uv.pack_islands(margin=...)` (bundled copy). Read signature.

## Evidence limits
Polycount notes the guidelines vary by engine filtering and mip mode; Roblox's filtering was not inspected.

## Next exercise
Bake one prop at 0 px and 8 px margin, view both in Studio from 50 studs on a low graphics setting, and capture the difference.

Related: [Track O index](INDEX.md) · [UV unwrapping for stylised props](30%20UV%20unwrapping%20for%20stylised%20props.md) · [Palette atlas texturing](37%20Palette%20atlas%20texturing.md) · [Normal and AO baking in Blender](40%20Normal%20and%20AO%20baking%20in%20Blender.md)
