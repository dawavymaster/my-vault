---
title: Recipe - rigid capes
tags: [research, claude-campaign, track-o, recipe, cape, r6, skins]
date: 2026-10-25
---
# Recipe - rigid capes

## Purpose
Model capes for R6 heroes (Superman, Thor, Batman, Kingdom Come Superman) as solid, properly closed meshes that hang believably, sway with the existing Cape133 system, and look like fabric rather than a board.

## Mechanism
SMASH capes are MeshParts flagged with the `Cape133` attribute in skin templates (Skins327 contract), which the skin system handles. Visually, a stylised cape reads through three things: the shoulder attachment line, a few large folds (not many small ones), and a hem shape. Valve's areas-of-rest principle applies: a cape is a large rest area; a couple of big folds and a subtle value gradient (lighter at the shoulders, darker at the hem, per Valve's top-to-bottom gradient) do more than detailed wrinkles. Track E covers folds in printed fabric ([Fabric folds and wrinkles on R6](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/12%20Fabric%20folds%20and%20wrinkles%20on%20R6.md)).

Single-sided cape sheets disappear from behind on Roblox (backface culling); DoubleSided costs extra and still shows no thickness.

## Application to Smash Universe
**Build**
1. Plane slightly wider than the torso (about 2.2 studs at the shoulders) flaring to 2.6 to 3.2 studs at the hem; length to the back of the knees or the version's length.
2. Subdivide lightly (about 8 x 12 faces), shape 3 to 5 large vertical folds by moving vertex columns back and forth (sine-like offsets 0.05 to 0.15 stud), more amplitude toward the hem.
3. Collar: roll the top edge forward over the shoulders, or tuck under a clasp/emblem plate (Superman's S clasp variant per version).
4. Solidify 0.04 to 0.06 stud, then bevel the rim 1 segment so the edge reads as cloth thickness.
5. Smooth shading throughout (fabric must never look faceted); Smooth by Angle with a high angle or plain smooth.
6. Origin at top centre (hinge).
7. Budget 500 to 2,000 tris.
8. UV: one island front, one back (or mirrored), 512 map or flat colour with a soft gradient; inner side a slightly darker shade of the cape colour.
9. Test on the R6 proxy in idle, run and attack poses: no clipping through the legs at rest; clearance from the back of the torso about 0.05 stud.

**Fold direction**: folds should fall vertically from the shoulder points; avoid symmetric zigzags that read as a curtain.

**Batman glide (2026-10-24 owner request)**: wings-spread glide is a separate pose or mesh state, handled in that hero's notes (`Blender/Batman326Glide`). Keep the cape's top line identical so the swap isn't visible.

## Failure checklist
- [ ] Single-sided cape (invisible from the front where it wraps).
- [ ] Many small wrinkles creating noise.
- [ ] Hard faceted folds.
- [ ] Cape intersecting legs in idle.
- [ ] Cape133 attribute missing in the template.

## Sources
- [vault] Blender/Skins327/CONTRACT.md (capes carry Cape133). Read.
- [official] Valve, Dota 2 Character Art Guide (areas of rest, value gradient), https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read.
- [official] Roblox, MeshPart DoubleSided and watertight specs. Read (notes 03, 18).
- [vault] Owner preferences 2026-10-24 (Batman glide), 2026-10-11 (smooth fabric). Read.

## Evidence limits
How Cape133 animates (sway amount, pivot expectation) was not read in code for this note.

## Next exercise
Read the Cape133 handling in the skin module snapshot (`Blender/_audit/src`, read-only) and record the pivot and size it expects.

Related: [Track O index](INDEX.md) · [Watertight meshes and backface culling](18%20Watertight%20meshes%20and%20backface%20culling.md) · [Recipe - lantern-method costume pieces](52%20Recipe%20-%20lantern-method%20costume%20pieces.md) · [Value structure for props and weapons](35%20Value%20structure%20for%20props%20and%20weapons.md)
