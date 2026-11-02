---
title: Cel versus soft shading on classic clothing
tags: [clothing, shading, style]
date: 2026-10-25
---
# Cel versus soft shading

## Purpose
Choose the right shading style per skin so suits stay comic-bold (owner praise) but not "too simple" (owner complaint).

## Mechanism
- **Soft (airbrush) shading**: low-hardness brush, gradients along edges. Common in Roblox clothing tutorials; reads "realistic fabric" but turns muddy and blurry on an R6 box at distance.
- **Cel (hard) shading**: shadow shapes with crisp edges, usually one or two tones. Comic flats + hard shadow is how print comics render costumes; Valve deliberately avoided pure cel shading in TF2 for more natural lighting but kept strong shape-based shadows and rim light.
- **Hybrid**: cel shapes for form shadows, very faint soft gradient for overall value, crisp highlights only on shiny materials. This is what the recipe uses.

Decision table:
| Material/fantasy | Style |
|---|---|
| Spandex hero suit (Superman, GL) | Hybrid: cel muscle and form shadows, faint gradient |
| Armour/metal (Thor discs, Prime gold) | Cel with hard spec crescents and reflected light band |
| Leather/cloth WWII gear (OG Cap) | More soft fold shading, stitched seams, cel only for cast shadows |
| Energy/construct (Lantern green) | Flat + glow rim, almost no shading (the light source itself) |

## Application to SMASH
Inked Steel UI is "real materials underneath, comic ink on top"; skins mirror it: hybrid shading plus a selective ink edge between colour fields. Keep cel shadows to **one tone** per colour (two tones only on the largest fields) to avoid banding at small size.

## Failure checklist
- [ ] Soft shading at full opacity hiding the comic flats.
- [ ] Three or more cel tones on a 64 px tall limb (banding).
- [ ] Mixed styles on one skin (soft torso, cel legs).
- [ ] Glossy spec on matte cloth.
- [ ] AI-look tell: plastic sheen on every surface regardless of material.

## Sources
- DevForum Basic Shirt Tutorial, https://devforum.roblox.com/t/basic-shirt-tutorial/2882921. Community.
- Game Developer TF2 article (avoided cel shading, kept rim light), https://www.gamedeveloper.com/art/in-depth-how-valve-makes-art-to-enhance-gameplay. Secondary.
- Clip Studio comic colouring guide, https://tips.clip-studio.com/en-us/articles/3771. Vendor tutorial.
- Search-summary lead: a video listing "box shading" and "lineart shading" as named Roblox shading styles (not retrieved). Unverified.

## Evidence limits
No side-by-side owner test yet of cel versus soft on the same skin.

## Next exercise
Make two OG Cap Shirt variants (soft vs hybrid), capture both in the lobby, and ask the owner which reads better.

Related: [INDEX](INDEX.md) · [Classic clothing shading recipe](10%20Classic%20clothing%20shading%20recipe%20for%20Figma.md) · [Material texture cues](15%20Material%20texture%20cues%20in%202D.md)
