---
title: Three levels of readability on an R6 body
tags: [skins, readability, tf2, value]
date: 2026-10-25
---
# Three levels of readability on an R6 body

## Purpose
Use Valve's Team Fortress 2 readability ladder (colour, then shape, then detail) as the layering order for every SMASH skin.

## Mechanism
Valve's TF2 team described three levels:
1. **Colour** identifies the group at a glance (team palettes, warm versus cool).
2. **Silhouette and shape** identify the class.
3. **Fine detail** is learned with time, and was concentrated around the chest, where weapons, vests, bandoliers and ties sit, so it stays visible at range.
They also used a **value gradient**: darker lower body, lighter upper torso, highest contrast at chest level where the weapon is held. Lighting moved warm-to-cool with shadows that never go fully black, inspired by J.C. Leyendecker's commercial illustration. Rim light separated characters from the background.

## Application to SMASH
Adapted ladder for a skin:
1. **Colour block** (read at 64 px): the two or three big colour fields on the Shirt/Pants. YellowBatman099: yellow chest triangle + black body + yellow boots.
2. **Head and prop shape** (read at 120 px): cowl ears, hair, cape, shield.
3. **Chest/waist detail** (shop and close camera): emblem, belt pouches, seams, muscle lines. Put the densest detail on the front torso and belt line, keep forearms and shins quieter.
4. **Value gradient**: darken boots/shins (or keep them a single block), keep the brightest value and highest contrast at the chest emblem. OG Thor in `all8_front.jpg` breaks this: yellow-black boot stripes are the loudest area and pull the eye to the feet.

## Failure checklist
- [ ] Brightest/highest-contrast area is not the chest.
- [ ] Detail spread evenly over all faces (nothing reads).
- [ ] Shadows painted pure black (#000) instead of a dark hue of the base.
- [ ] Two skins of different heroes share the same colour block.
- [ ] No separation from the lobby background (dark navy skins on the navy Hall of Justice floor).
- [ ] AI-look tell: uniform plastic gradient on every face, same highlight in the same place on every box.

## Sources
- Game Developer, "In-depth: How Valve makes art to enhance gameplay", https://www.gamedeveloper.com/art/in-depth-how-valve-makes-art-to-enhance-gameplay (read: three levels, chest detail, value gradient, Leyendecker, rim light). Secondary report.
- Valve NPAR 2007 slides, https://cdn.fastly.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2_Slides.pdf (search excerpt only: warm/angular vs cool/orthogonal team forms). Not opened.
- Valve GDC 2008 "Stylization with a purpose" PDF, https://cdn.steamstatic.com/apps/valve/2008/GDC2008_StylizationWithAPurpose_TF2.pdf (downloaded; text extraction failed; excerpt via search: "highest contrast at chest level"). Partially verified.

## Evidence limits
TF2 is a shooter with a fixed realistic-proportion body; R6 has a big flat torso face, which actually makes the chest focal area easier.

## Next exercise
Make a greyscale version of `all8_front.jpg` and mark where each skin's highest contrast sits.

Related: [INDEX](INDEX.md) · [Value grouping and value gradient](05%20Value%20grouping%20and%20value%20gradient.md) · [Detail distribution](08%20Detail%20distribution%20and%20resting%20areas.md)
