---
title: Artist workflow patterns from 80.lv
tags: [research, claude-campaign, track-o, workflow, 80lv, stylized, leads]
date: 2026-10-25
---
# Artist workflow patterns from 80.lv

## Purpose
Distil what several stylised-prop artists independently do, from 80.lv interviews, into a workflow SMASH can adopt, while marking these as individual practitioners' accounts (leads), not standards.

## Mechanism
Three interviews were opened in full; several more were seen as search summaries.

**Opened**
- **Anastasia Shedu, "Toro & Spirits" (Blender, 3D Coat, 2020)**: scale set with a human-sized cube; blockout of main shapes first; geometry only where it changes silhouette; hidden faces removed; Decimate on complex shapes; triangulate for engines; avoid n-gons and long thin triangles; pre-export checklist (normals, applied scale, origins, non-manifold). UVs: logical islands, straight edges, low distortion, few islands, padding, consistent texel density. AO and curvature baked and merged into base colour layers. Painted in neutral light, large to small shapes, then added contrast after paint-over tests.
- **Tim Paauwe, Warhammer High Elves sword (2019)**: timed stages (model 2 days, UV and bake 1, texture 4, render 2); identify silhouette-defining details for the target camera first; blockout from concept; support loops; mirror non-focal parts; seams at plane changes of 45°+, cut only where needed; a 2:1 texture when shells didn't fit square; Marmoset bake with cages; painted albedo with hue-shifted shadows and highlights; gradients for depth; roughness from a levelled greyscale of the albedo.
- **Willamis Rodrigues, "Coffin of Silent Oaths"**: hero prop with a story; blockout checking silhouette at distance; a material guide before high-poly; avoid perfectly sharp edges; quad-draw retopology with density on edges and curves, lean on flats; two material sets; consistent texel density; reused UVs; named high/low meshes and ID maps for baking; PBR layering wood then metal; hand-painted edge wear; roughness variation drives the read; three-point presentation lighting.

**Seen as summaries**: Marina Melo (PBR plus hand-painted colour variation), Artem Romanov and Aysu Hoscan (Wayfinder-style scythes; position gradients, hand-painted height anchors, about 90% hand-painted), Darena Georgieva (values in black and white first; subtle stylisation filter), Ken C (gradient masks then stylisation filter).

**Common pattern** across all: blockout and silhouette first; topology only where it shows; deliberate UVs with consistent density; bake AO (and curvature) and fold it into colour; paint big to small; gradients for depth; hue-shift shading; roughness variation for material read; check values in greyscale; evaluate under presentation lighting.

## Application to Smash Universe
Adopt the pattern as the default stage order in every prop job, with SMASH's evidence additions:
1. Reference packet and version choice.
2. Blockout with R6 proxy; silhouette renders (gate).
3. Secondary forms; bevels; normals.
4. UVs with padding and density check.
5. Bakes (AO, light) and composite; painting big to small; value check in greyscale (gate).
6. Roughness and metal where useful.
7. Validation script; export; Studio capture in arena lighting (gate).
Time-box like Paauwe: write the stage plan with estimates at the start; review at each gate instead of at the end.

## Failure checklist
- [ ] Treated one artist's preference as a rule.
- [ ] Skipped gates to save time.
- [ ] Evaluated only in presentation lighting, not the game.

## Sources
- [lead] 80.lv, Toro & Spirits (Shedu), https://80.lv/articles/toro-spirits-making-a-hand-painted-prop-in-blender-and-3d-coat. Read via fetch.
- [lead] 80.lv, Warhammer Weapon (Paauwe), https://80.lv/articles/recreating-a-warhammer-weapon-in-hand-painted-style-001agt-002mrs-004adk. Read via fetch.
- [lead] 80.lv, Coffin (Rodrigues), https://80.lv/articles/how-to-turn-the-concept-of-a-coffin-into-a-stylized-and-detailed-3d-prop. Read via fetch.
- [lead] 80.lv search summary covering Melo (https://80.lv/articles/combining-pbr-hand-painted-texturing-in-stylized-new-york-cafe-scene), Romanov (https://80.lv/articles/how-to-sculpt-and-texture-a-stylized-wayfinder-inspired-scythe), Hoscan (https://80.lv/articles/creating-hand-painted-wayfinder-inspired-scythe-with-substance-3d), Georgieva (https://80.lv/articles/modeling-and-texturing-an-interesting-hand-painted-game-ready-3d-character), Ken C (https://80.lv/articles/breakdown-toon-style-character-with-inking-in-zbrush-substance-3d). Summaries only.

## Evidence limits
Three articles read through a fetch summariser, not verbatim. Artists used Substance, Marmoset, 3D Coat and ZBrush, which SMASH doesn't have; Blender equivalents are proposed in the linked notes.

## Next exercise
Pick one opened interview and redo its prop stages in Blender only, noting where the Blender substitute falls short.

Related: [Track O index](INDEX.md) · [Silhouette-first blocking](19%20Silhouette-first%20blocking.md) · [Hand-painted versus PBR on Roblox](33%20Hand-painted%20versus%20PBR%20on%20Roblox.md) · [Stylised asset review rubric](74%20Stylised%20asset%20review%20rubric.md)
