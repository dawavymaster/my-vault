---
title: Recipe - modular building kit
tags: [research, claude-campaign, track-o, recipe, modular, environment, maps]
date: 2026-10-25
---
# Recipe - modular building kit

## Purpose
Design a modular kit for SMASH arenas and the lobby (Metropolis Crossroads, Hall of Justice, Kahndaq) so buildings assemble quickly, snap precisely, share textures and can be updated everywhere at once.

## Mechanism
Roblox's guidance across three official sources:
- **Grid**: pick one grid and keep it. Beyond the Dark used 16 studs; Modern City used 7.5; the laser-tag kit 5. Every piece's width and height must be a multiple of the smallest piece so pieces still align after rotating.
- **Pivots**: one consistent pivot convention per kit, usually the forward-most lower corner.
- **Few pieces**: a handful of versatile pieces beats many one-offs; add pieces only when needed.
- **Packages**: convert every piece and every SurfaceAppearance to a package (nested packages) before populating, so an edit propagates to all copies (Beyond the Dark updated 1,000+ wall panels at once).
- **Split large pieces by part** under a Model (UpperTrim, LowerTrim, Wall) so each can take its own material and settings, and unnecessary parts can be removed.
- **Snapping in Studio**: set move snap to the grid and rotate snap (45° or 90°); turn off collisions while assembling; move one piece at a time.
- **Variety**: swap MaterialVariants and SurfaceAppearances, tint, add grunge decals to break repetition, dress with props.
- **Test** from several viewpoints for clashing geometry; clashes usually mean an inconsistent pivot.

Polycount's Units page makes the same point: modular meshes should snap to a unit grid.

## Application to Smash Universe
**Grid**: 4-stud base unit (fine enough for R6 doors and windows), storey 12 studs (matches the pipeline's storey). Piece sizes from {4, 8, 12, 16} x {4, 12, 24}.

**Core piece list** (per arena theme): wall 8 x 12, wall 4 x 12, corner (outer/inner), door wall 8 x 12, window wall 8 x 12, floor 8 x 8, stair 8 x 12 rise, column, cornice/trim strip 8 long, roof edge, arch (Kahndaq).

**Blender**
1. Build all pieces in one file on the grid; origin at the forward lower-left corner (`origin_set` to a cursor at that corner).
2. Trim sheet UVs for edges and openings; tiling material faces left for MaterialVariants.
3. Each piece one object per material; names `K196_Wall_8x12_A_Stone`, `..._Trim`.
4. Bevel exposed edges consistently (same width on all pieces, so seams match).
5. Export pieces at origin (not world position) for the kit; maps assembled in Studio or exported in world position for one-off layouts (current pipeline does the latter).

**Studio**: import once as packages; assemble with grid snap; collision as simple boxes on walls and floors; trims Hull; doorways precise.

**Kit versus bespoke**: hero landmarks (Hall of Justice facade, Black Adam statue) stay bespoke; everything around them modular.

## Failure checklist
- [ ] Mixed grids between pieces.
- [ ] Pivots inconsistent (snapping gaps after rotation).
- [ ] Pieces imported as plain models, not packages.
- [ ] Trim bevel widths different between pieces (visible seams).
- [ ] Too many one-off pieces.

## Sources
- [official] Roblox, Assemble modular environments, https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments. Read in full.
- [official] Roblox, Beyond the Dark building architecture, https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture. Read in full.
- [official] Roblox, Develop polished assets (design modular kits), https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets, and Assemble an asset library (packages), https://create.roblox.com/docs/tutorials/curriculums/environmental-art/assemble-an-asset-library. Read.
- [community wiki] Polycount, Units and Modular environments, http://wiki.polycount.com/wiki/Units. Read.
- [vault] 05 Models and Materials/Production Guides/Blender pipeline.md (storey 12 studs, world-position map export). Read.

## Evidence limits
The 4-stud grid is a proposal. SMASH arenas so far are largely bespoke world-position exports; switching to packages changes the install workflow and needs the owner's agreement.

## Next exercise
Greybox a 6-piece Kahndaq kit (two walls, corner, door, floor, trim) on the 4-stud grid and assemble one house in a Blender scene to test fit.

Related: [Track O index](INDEX.md) · [Pivots and origins by asset type](16%20Pivots%20and%20origins%20by%20asset%20type.md) · [Trim sheets for SMASH maps](38%20Trim%20sheets%20for%20SMASH%20maps.md) · [Recipe - landmark statue](57%20Recipe%20-%20landmark%20statue.md)
