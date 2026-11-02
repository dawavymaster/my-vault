---
title: Material texture cues in 2D clothing
tags: [clothing, materials, texture, rendering]
date: 2026-10-25
---
# Material texture cues in 2D

## Purpose
Make spandex, leather, metal, canvas and chainmail read differently on a classic clothing image, which is a flat texture on Plastic-like R6 parts.

## Mechanism
Materials are recognised mostly by **how they handle light**, not by surface pattern: highlight size and sharpness, contrast between light and shadow, and reflected colour. Comic colourists give metal a reflective sheen and strong value jumps (Marvel cover walkthrough, Iron Man). Pattern (weave, grain) is a weak, close-range cue; the DevForum guides recommend adding noise sparingly for realism.

| Material | Highlight | Shadow | Pattern (Overlay 5-12%) |
|---|---|---|---|
| Spandex | broad soft highlight on top planes | medium, hue-shifted | none or very fine noise |
| Leather | small sharp crescents, edges catch light | dark, warm | fine grain, stitch dashes |
| Polished metal/gold | very sharp, high-contrast bands; reflected light at bottom edge | near-black hue-shifted bands | none; use horizontal reflection bands |
| Canvas/wool (WWII) | no spec, soft | soft, low contrast | weave tile, slight colour noise |
| Chainmail | dotted highlights in rows | dark gaps | dot/ring tile 4-6 px |
| Energy construct | none; edges glow | none | none; use rim glow colour |

## Application to SMASH
- Superman-Prime gold: draw it like metal (bands), not like yellow fabric, then the non-mesh gold glare VFX the owner requested adds sparkle *on top* instead of being the only shine.
- OG Thor: chainmail arms (dot tile), metal discs (sharp bands), cloth trousers.
- OG Cap: canvas trousers, leather straps/boots/gloves, cloth shirt: three materials = rich without adding 3D.
- GL Batman: matte black (no gloss! the rejected shells were glossy), green energy field with soft inner glow.

## Failure checklist
- [ ] Every material has the same highlight.
- [ ] Pattern overlay readable at 64 px (too strong).
- [ ] Gloss on large black areas (specular blobs).
- [ ] Metal painted as flat yellow/grey with a soft gradient.
- [ ] AI-look tell: generic "carbon fibre" or hex-mesh texture on a comic hero.

## Sources
- Gigazine report on a Marvel cover colourist video (metallic sheen for armour), https://wbgsv0a.gigazine.net/gsc_news/en/20240422-comic-cover (search summary). Secondary.
- DevForum ScenicRose guide (noise, highlights for realism), https://devforum.roblox.com/t/learning-to-design-2d-clothing-scenicrose/1330543. Community.
- Visual inspection: `owner_glbatman_shop.png` (gloss on black shells).

## Evidence limits
The table is an original synthesis from general rendering knowledge; percentages need tuning in Studio lighting.

## Next exercise
Make a 6-swatch material sheet at 64 x 128 (one limb face each) in Figma and test it on an R6 rig in the lobby lighting.

Related: [INDEX](INDEX.md) · [Cel versus soft shading](11%20Cel%20versus%20soft%20shading.md) · [Glow and metallic suits](21%20Glow%20metallic%20and%20special%20suits.md)
