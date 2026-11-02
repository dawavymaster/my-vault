---
title: 9-slice from Figma to Roblox
tags: [ui, 9-slice, roblox, figma, technical]
date: 2026-10-25
---
# 9-slice from Figma to Roblox

## Purpose
Keep Inked Steel's cut corners, ink edges and bevels crisp at any panel size.

## Mechanism (official)
Set an ImageLabel/ImageButton `ScaleType` to `Slice`, then define `SliceCenter` (in source-image pixels) or use Studio's 9-Slice Editor. Corners (1, 3, 7, 9) never scale; top/bottom edges stretch horizontally; left/right edges stretch vertically; the centre stretches both ways. Gotchas: set ScaleType first; the image needs a valid asset id before the editor opens; editor offsets are not the same numbers as SliceCenter (don't copy between them). `SliceScale` scales the corner size (not covered on the page read; check API).

## Application to SMASH
Designing a slice source in Figma:
- Canvas e.g. 128 x 128 at 2x. Put the **26 px cut corner** entirely inside one corner slice (corner slice >= cut + ink + shadow, e.g., 40 px at 2x).
- Edges (between corners) must be **uniform along their length**: ink line + bevel highlight only, no gradient changes along the edge.
- Centre: flat gunmetal or a vertical-only gradient (vertical gradients survive horizontal stretch but stretch vertically; prefer a separate UIGradient on a child frame for the top-lit look).
- Halftone: never inside the 9-slice centre; overlay a tiled ImageLabel masked by UIGradient (Inked Steel recipe).
- Asymmetric panels (one cut corner) need the cut in its own corner slice; other corners square.
- Soft shadow: separate 9-slice image behind the panel offset (4,5), so the panel itself stays crisp.

Values: if the source is 128 px with 40 px corners, `SliceCenter = Rect.new(40, 40, 88, 88)`; use `SliceScale` 0.5 if the image was exported at 2x and should display at 1x corner size.

## Failure checklist
- [ ] Corner cut crossing into an edge slice (stretched diagonal).
- [ ] Gradient along an edge (smears when stretched).
- [ ] Shadow baked into the panel image (shadow stretches unevenly).
- [ ] Editor offsets pasted into SliceCenter.
- [ ] Halftone stretched in the centre.

## Sources
- Roblox, "9-slice design", https://create.roblox.com/docs/ui/9-slice (read). Official.
- Figma forum 9-slice request, https://forum.figma.com/suggest-a-feature-11/true-9-slice-feature-request-43105 (search summary). Community.
- Vault Inked Steel build recipe.

## Evidence limits
The SliceScale advice is from general Roblox knowledge, not the page read; test it.

## Next exercise
Export one gunmetal cut-corner panel, set it up in a test ScreenGui at three sizes, and capture.

Related: [INDEX](INDEX.md) · [Figma workflow](39%20Figma%20workflow%20for%20game%20UI.md) · [Roblox UI scaling](40%20Roblox%20UI%20scaling%20and%20constraints.md)
