---
title: Seam continuity across template faces
tags: [clothing, template, technical, alignment]
date: 2026-10-25
---
# Seam continuity across template faces

## Purpose
Prevent the most visible "amateur" flaw of classic clothing: stripes, belts, cuffs and gradients that break at the box corners or between Shirt and Pants.

## Mechanism
Each R6 part is a box; its faces are separate rectangles on the template. A horizontal band must sit at the **same y offset within each face** of that part to wrap cleanly. Vertical elements that cross from the torso front to a side face must meet at the shared edge. The Shirt's torso bottom and the Pants' torso top print onto the same torso box, so waist bands must agree. The ScenicRose guide names misaligned pieces as a frequent problem on the normal template; the official page warns that boots drawn too high read as trousers.

## Application to SMASH
- Use Figma **components for bands**: one "belt band" component, instanced into torso FRONT, both sides and BACK at identical local y. Same for glove cuffs (all four arm faces) and boot tops (all four leg faces).
- Gradients: apply the form gradient per face with the same stops, so corners don't jump.
- Wraparound designs (OG Cap's stripes): the stripe pitch must divide the face height equally, and front/side/back faces start the stripe at the same y.
- Diagonals (sashes, chest triangle edges) that reach a side face continue at the matching height on that side face.
- Pants vs Shirt: keep a 4-6 px overlap zone at the torso bottom where both carry identical colour, so whichever layer wins, no gap shows.

## Failure checklist
- [ ] Belt at different heights on front and side.
- [ ] Cuff stripes shifted between arm faces.
- [ ] Gradient seam visible at the box corner.
- [ ] Pants waistband and shirt bottom mismatched in colour.
- [ ] Limb top/bottom 64 x 64 faces left blank (visible from above and when arms raise).
- [ ] AI-look tell: one continuous picture painted across the whole canvas ignoring face boundaries.

## Sources
- Roblox Creator Hub classic clothing, https://create.roblox.com/docs/art/classic-clothing (region layout; shoe placement warning). Official.
- DevForum ScenicRose guide, https://devforum.roblox.com/t/learning-to-design-2d-clothing-scenicrose/1330543 (misalignment as frequent problem; advanced template for alignment). Community.

## Evidence limits
Overlap behaviour between Shirt and Pants on the torso is from project practice, not documented officially in what was read.

## Next exercise
Build band components in the Figma template and verify a stripe wraps on an R6 rig with a 360-degree Studio capture.

Related: [INDEX](INDEX.md) · [Classic clothing template anatomy](09%20Classic%20clothing%20template%20anatomy.md) · [Readability at distance test](17%20Readability%20at%20distance%20test%20protocol.md)
