---
title: UV unwrapping for stylised props
tags: [research, claude-campaign, track-o, uv, texturing, blender]
date: 2026-10-25
---
# UV unwrapping for stylised props

## Purpose
A repeatable unwrap method for SMASH props that keeps textures crisp, seams hidden and layouts readable to the next person (or helper) who paints them.

## Mechanism
UVs are 2D coordinates per vertex, 0 to 1, that place the texture on the mesh. Roblox allows one UV set, all inside 0 to 1, overlaps permitted.

Polycount's best-practice summary, drawn from production characters in games such as Overwatch and Valorant: make UVs human-readable (islands upright, grouped logically), orient panels horizontally or vertically so painted lines follow the pixel grid, and leave enough padding for downsampling. It notes that hand-made UVs signal production experience more than auto-packing.

Seam placement rules from Polycount's baking workflow and Paauwe (80.lv):
- Split UVs at every hard edge (where normals split) when using tangent-space normal maps; seams elsewhere waste vertices.
- Put seams where the shape changes plane by about 45° or more, and where they are hidden (undersides, inside grooves, behind straps).
- Each seam adds vertices in the engine, so cut only where needed.

Blender tools:
- **Mark Seam** + **Unwrap** (Angle Based, Conformal, or Minimum Stretch methods): best for organic or curved parts.
- **Smart UV Project**: cuts by an angle limit and projects each group along its average normal. Good for mechanical props and architecture. Parameters include angle limit and island margin.
- **Average Islands Scale** then **Pack Islands** (with margin): equalises density and packs.
- **Lightmap Pack**: one island per face; unsuitable for painting.

## Application to Smash Universe
Procedure per prop:
1. Apply scale. Mark seams on hard edges and hidden boundaries.
2. Unwrap organics with Angle Based; use Smart UV Project (angle about 66°) for blocky hard-surface parts, then fix anything ugly by hand.
3. Straighten islands that are rectangular in reality (hammer faces, shield stripes, belt bands) so painted bands are pixel-straight (UV Squares-style straightening, or Follow Active Quads).
4. Average Islands Scale for uniform density; then scale up focal islands by up to 1.5 to 2 times (hammer face, shield front) and shrink hidden ones (undersides). Keep the ratio deliberate and noted; Roblox streaming prefers near-uniform density ([Texture streaming memory and duplicate IDs](06%20Texture%20streaming%20memory%20and%20duplicate%20IDs.md)).
5. Stack mirrored halves where symmetric ([Symmetry and mirroring workflow](27%20Symmetry%20and%20mirroring%20workflow.md)).
6. Pack with margin per the padding table ([Edge padding and mip bleeding](32%20Edge%20padding%20and%20mip%20bleeding.md)); orient islands upright.
7. Check with a checker texture at gameplay and close-up distance.

For flat-colour or palette-atlas props, UV islands simply sit inside colour cells; precision unwrapping isn't needed ([Palette atlas texturing](37%20Palette%20atlas%20texturing.md)).

## Failure checklist
- [ ] Islands outside 0 to 1, or a leftover second UV map.
- [ ] A seam across a focal face.
- [ ] Stretched checker squares on curved parts.
- [ ] Painted stripes wobbling because the island wasn't straightened.
- [ ] Auto-packed with zero margin.

## Sources
- [community wiki] Polycount, Texture Coordinates, http://wiki.polycount.com/wiki/Texture_Coordinates. Read in full: UV best practices, address modes.
- [community wiki] Polycount, Texture Baking (split UVs at hard edges, padding), http://wiki.polycount.com/wiki/Texture_Baking. Read.
- [official] Blender manual, UV editing operators, https://docs.blender.org/manual/en/latest/modeling/meshes/editing/uv.html (bundled copy). Read: Unwrap, Smart UV Project, Lightmap Pack.
- [official] Blender API, bpy.ops.uv (smart_project, unwrap, average_islands_scale, pack_islands signatures; bundled copy). Read.
- [official] Roblox, Create seams and unwrap, https://create.roblox.com/docs/art/accessories/creating/unwrapping. Read.
- [lead] 80.lv, Paauwe Warhammer sword (seams at 45°+, seams add vertices), https://80.lv/articles/recreating-a-warhammer-weapon-in-hand-painted-style-001agt-002mrs-004adk. Read via fetch.

## Evidence limits
The 66° Smart UV angle and the focal scale-up factors are common practice, not values from a cited source.

## Next exercise
Unwrap the Mjolnir blockout following the steps, render a checker at gameplay distance, and record island count and seam count.

Related: [Track O index](INDEX.md) · [Texel density for Roblox](31%20Texel%20density%20for%20Roblox.md) · [Edge padding and mip bleeding](32%20Edge%20padding%20and%20mip%20bleeding.md) · [Normal and AO baking in Blender](40%20Normal%20and%20AO%20baking%20in%20Blender.md)
