---
title: Classic clothing template anatomy (585 x 559)
tags: [clothing, template, roblox, technical]
date: 2026-10-25
---
# Classic clothing template anatomy

## Purpose
Exact region map for Roblox classic Shirt and Pants images so Figma frames line up with the R6 body, plus the official facts on sizes, testing and upload.

## Mechanism (official)
Roblox's classic clothing page: the Shirt and Pants templates use 128 x 128 squares for FRONT and BACK, 64 x 128 tall rectangles for torso sides and the four sides of each arm/leg, 128 x 64 for torso UP/DOWN, and 64 x 64 for the top and bottom of limbs. Export PNG or JPG. Test free in Studio on a block rig by inserting a Shirt/Pants and assigning the image. Upload via Creator Dashboard > Avatar Items > Classics (80 Robux per submission per the current page; an older community tutorial says 10). Shoe designs belong near the bottom of the leg region, otherwise they look like part of the trousers.

The full image is **585 x 559** (community-standard canvas, confirmed by the ScenicRose DevForum guide and by this project's own code).

## Project region coordinates
From `Blender/Absolute326/Batman/src/mask_templates.py` (used successfully for the 326 skins), x, y, w, h:
- Torso: UP (231, 8, 128, 64); FRONT (231, 74, 128, 128); DOWN (231, 204, 128, 64); side (165, 74, 64, 128); side (361, 74, 64, 128); BACK (427, 74, 128, 128).
- Limb tops: (217, 289, 64, 64) and (308, 289, 64, 64). Limb bottoms: (217, 485, 64, 64) and (308, 485, 64, 64).
- Limb sides (y = 355, 64 x 128): x = 19, 85, 151, 217 (first limb) and 308, 374, 440, 506 (second limb).
On a Shirt these limb regions are the arms; on Pants the same layout is the legs, and Pants also print the torso regions (lower part used for the belt/waist).

Face order inside each limb strip follows the official template labels (L, B, R, F for one limb; F, L, B, R for the other). **Verify against the official template overlay before painting asymmetric details** (e.g., Cap's single shield-arm strap).

## Application to SMASH
- Make one Figma component "R6 Template 585" with each region as a named frame and the guides locked; every skin frame instances it.
- Keep 2 px of colour bleed past each region edge inside its own region, never into the gap (gaps must stay transparent; the mask script enforces this).
- Torso front 128 x 128 is the poster: the emblem field and chest design live here.

## Failure checklist
- [ ] Canvas not exactly 585 x 559.
- [ ] Shirt and Pants waistlines don't meet (belt drawn on one only, or at different heights).
- [ ] Limb face order swapped, so a stripe meant for the outside of the arm is on the inside.
- [ ] Boots drawn too high on the leg (looks like trousers).
- [ ] Any text, number, logo or watermark (owner/ToS rule: no text in textures).
- [ ] AI-look tell: image generated as a single picture of a suit and squeezed into the template, so faces don't continue round corners.

## Sources
- Roblox Creator Hub, "Classic clothing", https://create.roblox.com/docs/art/classic-clothing (read: region sizes, testing, upload, fee, shoe placement). Official.
- DevForum, "Learning to design 2d clothing | ScenicRose", https://devforum.roblox.com/t/learning-to-design-2d-clothing-scenicrose/1330543 (read: 585 x 559 canvas, transparent outline, alignment mistakes). Community.
- DevForum, "Basic Shirt Tutorial", https://devforum.roblox.com/t/basic-shirt-tutorial/2882921. Community.
- Local: `Blender/Absolute326/Batman/src/mask_templates.py`, `Blender/Absolute326/CONTRACT.md`.

## Evidence limits
The official page did not state the 585 x 559 total or region coordinates; these come from community sources and project code that produced working skins.

## Next exercise
Do not use a numbered test texture (no-text rule). Paint each face a different flat colour, apply it in a private Studio test on an R6 rig, and record which colour lands on which face.

Related: [INDEX](INDEX.md) · [Classic clothing shading recipe](10%20Classic%20clothing%20shading%20recipe%20for%20Figma.md) · [Seam continuity across faces](16%20Seam%20continuity%20across%20template%20faces.md)
