---
title: Inked Steel replacement components for the banned AI-look elements
tags: [ui, components, inked-steel, figma, owner-feedback]
date: 2026-10-25
---
# Inked Steel replacement components

## Purpose
Concrete redesign specs for the four elements the owner named as AI-look (VIP ACTIVE pill, [VIP] tag, Weekly Mega Pack card frame, ALL HEROES / CUTSCENE buttons), using the Inked Steel tokens and the owner's own references.

## Mechanism
The owner's references solve the same jobs with chunky, angled, filled shapes: the shop crate cards use a **solid coloured top band** plus a dark body; prices sit on **bevelled gold and green slabs**; level and cash use **slanted parallelograms**; the close button is a **pentagon with an ink rim**. Persona 5 shows that a status can be shown by a shape change and colour flip rather than a glowing outline. Replace "outline + glow" with "fill + ink + bevel + angle".

## Specs (Figma, then 9-slice in Roblox)
Tokens: Ink #0B0C10 / stroke #050608, Gunmetal #1B1E25, Steel #2C313B, Gold #F5C542, Gold deep #B8860B, Paper #F2EBDD, Action red #E0362B. Shadow: soft, offset (4,5), blur 5, black 80%.

**1. VIP ACTIVE status (was a rounded pill with thin glowing stroke)**
- Shape: slanted parallelogram tag, skew ~12 degrees, height 32 px, no radius.
- Fill: bevelled gold gradient (#FFE7A0 > #F5C542 > #8E6A12, rotation 90).
- Edge: 3 px ink outline; small notch cut on the left end.
- Text: "VIP" Oswald Bold 20 px black on gold + "ACTIVE" Oswald 16 px in a dark steel inset block on the right half (two-part tag, like the "2X CASH" sub-tag in the reference).
- State off: steel fill, desaturated, no glow.
**2. [VIP] chat/name tag**
- Small solid gold shield or chevron badge (16-20 px) left of the name, ink outline 2 px, no brackets, no stroke glow.
**3. Weekly Mega Pack card frame (was rounded card with thin coloured border and glints)**
- Body: gunmetal plate, one 26 px cut corner top-right, 3 px ink edge.
- Header: solid rarity-colour band 18-24 px tall across the top (as in shop crates), title in Oswald with black stroke, slightly overlapping the art tile.
- Art: square tile with the pack render, halftone only at its bottom shadow.
- Price: gold bevel slab button (chunky, 3 px ink, inner top highlight 1 px #FFE7A0) + green Robux slab.
- Progress (weekly goal): slanted bar, gold fill, red damage-style trail for recent gain.
- No corner sparkles; if emphasis is needed, a single static Paper caption "BEST VALUE" tag angled across the corner.
**4. ALL HEROES / CUTSCENE buttons (were rounded outlined buttons)**
- Shape: steel slab with a slanted right edge (or hex medallion if it is navigation).
- Default: Steel #2C313B fill, top-lit gradient, 3 px ink, label Oswald Bold white with 2 px black stroke.
- Selected: fill flips to Gold, label to black, button lifts 4-6 px (position offset) with shadow growing; no glow.
- Pressed: drops 2 px, shadow shrinks.
- Disabled: gunmetal, label 50% steel hi, no stroke change.

## Application to SMASH
Build these as Figma components with variants (default/hover/selected/pressed/disabled), export 9-slice PNGs, and record the image ids in `UI_IDS` (LoadingScreen182) per Inked Steel recipe. Update screens in an authorised session only.

## Failure checklist
- [ ] Any replacement still uses a thin stroke as its main edge.
- [ ] Glows or corner glints re-added "for polish".
- [ ] Radius creeping back via UICorner defaults.
- [ ] Selected state only changes outline colour.
- [ ] Gold used on non-currency/non-premium elements (dilutes meaning).

## Sources
- Owner references `11 UI and UX/SMASH UI/refs/ref-shop-crates.webp`, `ref-daily-rewards.webp`, `ref-level-and-cash-bars.png` (shop and daily opened this session); `11 UI and UX/SMASH UI/UI direction - Inked Steel.md` tokens and recipe.
- Mechanics of Magic Persona 5 analysis (selection by size/colour change), https://mechanicsofmagic.com/2022/04/23/visual-design-of-games-persona-5/. Analysis blog.
- Impeccable anti-patterns, https://mintlify.wiki/pbakaus/impeccable/concepts/anti-patterns. Practitioner.

## Evidence limits
Specs are proposals; not yet drawn or owner-approved. The level/cash reference image was not reopened in this session (described from the UI INDEX table).

## Next exercise
Draw the VIP tag and the ALL HEROES button in Figma with all variants and compare against the shop crate reference side by side.

Related: [INDEX](INDEX.md) · [UI anti-AI-look checklist](29%20UI%20anti-AI-look%20checklist.md) · [9-slice from Figma to Roblox](41%209-slice%20from%20Figma%20to%20Roblox.md) · [UI direction - Inked Steel](../../SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md)
