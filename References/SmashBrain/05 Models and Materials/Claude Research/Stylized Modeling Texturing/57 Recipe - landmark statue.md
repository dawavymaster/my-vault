---
title: Recipe - landmark statue
tags: [research, claude-campaign, track-o, recipe, landmark, statue, environment]
date: 2026-10-25
---
# Recipe - landmark statue

## Purpose
Build a hero landmark (a Black Adam statue in Kahndaq, a hero statue at the Hall of Justice) that reads from across the arena, survives close cutscene shots, and stays inside the per-mesh limits.

## Mechanism
A landmark is primarily a silhouette at long range and a surface at short range. Diablo III and Overwatch both treat environments as clear, readable stages for characters; Blizzard's "gameplay over art" principle means a landmark orients players but must not compete with fighters. Roblox's 20,000-triangle per-mesh cap and the house 20k landmark allowance set the geometry ceiling; larger statues split into parts by material or region.

Two routes:
1. **Composed primitives** (boxes, lathes, extrusions) shaped to a stylised blocky hero, matching SMASH's R6 look. Cheap, crisp, on-style.
2. **Sculpt then decimate** for organic, heroic statues (muscle, drapery). More realistic; needs decimation, smooth shading and careful UVs.

For a blocky R6 game, a statue of an R6 hero in a heroic pose is literally on-style: scale up the R6 proportions (a 5-stud hero becomes a 25 to 40-stud statue) and add a sculpted cape and base.

## Application to Smash Universe
**Build (route 1, recommended for hero statues)**
1. Pose the R6 proxy in the hero's signature pose (in Blender, rigid parts rotated at shoulder and hip pivots like R6 joints).
2. Scale by 6 to 8 times; replace each box with a beveled, slightly tapered stone version (bevel about 2% of the part size, 2 segments).
3. Add head features as relief (face planes, hair as stylised stone mass is fine for a statue; this is not avatar hair).
4. Cape: sculpted folds per [Recipe - rigid capes](54%20Recipe%20-%20rigid%20capes.md), scaled.
5. Plinth: modular stone blocks with the arena trim sheet.
6. Weathering: stone MaterialVariant or a 1024 colour map with soft AO bake; gold leaf accents in Kahndaq's palette (metal 1, roughness 0.35).
7. Budget: 5,000 to 15,000 tris per mesh; split into figure, cape, plinth.
8. RenderFidelity Automatic; check silhouette at 300+ studs.
9. Collision: Box or Hull on the plinth; figure non-collidable above jump height unless it's part of the route.

**Route 2** (sculpt): sculpt in Blender, Decimate to budget, smooth shade, unwrap, bake AO from the high-poly; watch for faceting at decimation.

Text on plinths (names, plaques) is forbidden in textures; use relief shapes or nothing.

## Failure checklist
- [ ] Single mesh over 20k triangles.
- [ ] Plaque or inscription with letters.
- [ ] Statue competes with fighters in value or saturation (too bright).
- [ ] Faceted sculpt after decimation.
- [ ] Silhouette unreadable from the far spawn.

## Sources
- [official] Roblox, General mesh specifications (20k), https://create.roblox.com/docs/art/modeling/specifications. Read.
- [secondary] 80.lv, Blizzard art philosophy in Diablo III (gameplay over art), https://80.lv/articles/blizzard-art-philosophy-in-diablo-iii/. Read via fetch.
- [vault] 05 Models and Materials/Production Guides/Blender pipeline.md (landmarks up to 20k); Owner preferences 2026-10-11 (Kahndaq gold, smooth statues). Read.

## Evidence limits
Route recommendation is a style proposal; no SMASH statue was examined.

## Next exercise
Pose the R6 proxy as Black Adam, scale x7, and render a silhouette from the arena's far spawn distance to check readability before any detail.

Related: [Track O index](INDEX.md) · [Recipe - modular building kit](56%20Recipe%20-%20modular%20building%20kit.md) · [LOD and decimation on Roblox](29%20LOD%20and%20decimation%20on%20Roblox.md) · [Triangle budgets by asset class](26%20Triangle%20budgets%20by%20asset%20class.md)
