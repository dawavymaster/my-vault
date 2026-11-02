---
title: Comic colouring pipeline adapted to clothing
tags: [clothing, comics, colouring, pipeline]
date: 2026-10-25
---
# Comic colouring pipeline for clothing

## Purpose
Borrow the professional comic colourist workflow (the source look of the heroes) as the order of operations for every suit texture.

## Mechanism
In comics, a **flatter** fills every inked region with one solid colour; the colourist picks those flats for mood, then renders highlights and shadows to make forms three-dimensional and materials read (shiny, metallic), then adds special effects (glows, energy) on top. Flats are kept pixel-clean so selections stay easy (Wikipedia "Flatter", Laura Martin interview, Clip Studio guide). In Clip Studio's stack: flats, a Hue/Sat/Luminosity shadow correction layer (example values: saturation +15, luminosity -30), ambient fills in Color/Soft Light at 25-30%, light fills in Screen/Add, then line art and colour holds (coloured line art) on top.

## Application to SMASH
Order for Figma:
1. **Ink plan** (optional sketch): where the colour fields and seams are.
2. **Flats** (the comic suit, like the lantern skins). Get owner-level approval of flats first; they are the primary read.
3. **Shadow pass**: hue-shifted dark per flat (equivalent of +15 saturation, -30 luminosity).
4. **Ambient pass**: one colour wash per skin mood at 10-25% (cool blue for KC Superman's grim future, warm for OG Cap's WWII sepia).
5. **Light pass**: Screen/Plus highlights.
6. **Colour holds**: seams and edges drawn in a darker hue of the area instead of black (softer, more painterly), ink black only for major field boundaries.
7. **Effects**: none in texture; glows are non-mesh VFX at runtime (vault VFX rule).

Checkpoint: share flats-only and rendered versions together so a reviewer can see the rendering did not destroy the read.

## Failure checklist
- [ ] Rendering started before the flats read.
- [ ] Shadows made by lowering opacity of black (greys the colour).
- [ ] Glow painted into the texture (cannot animate, looks dirty when not lit).
- [ ] Ink lines all pure black.
- [ ] AI-look tell: generated "comic" texture with fake halftone everywhere and no flats logic.

## Sources
- Wikipedia "Flatter", https://en.wikipedia.org/wiki/Flatter (search summary). Secondary.
- Scholastic Art, Laura Martin "Coloring comics", https://art.scholastic.com/pages/archives/articles/coloring-comics.html (search summary). Secondary interview.
- Clip Studio, "Layers for Comics: Coloring", https://tips.clip-studio.com/en-us/articles/3771 (read). Vendor tutorial.
- Comic Book Yeti colourist explainer, https://www.comicbookyeti.com/post/2018/09/12/colorists-what-why (search summary only). Lead.

## Evidence limits
Professional comic pipelines are for print pages; R6 clothing is tiny and seen under 3D lighting, so contrast must be stronger than in print.

## Next exercise
Produce flats-only and fully rendered GL Batman Shirt side by side and run the 64 px test on both.

Related: [INDEX](INDEX.md) · [Classic clothing shading recipe](10%20Classic%20clothing%20shading%20recipe%20for%20Figma.md) · [Colour scripts](06%20Colour%20scripts%20and%20palette%20limits.md)
