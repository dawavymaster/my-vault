---
title: Classic clothing shading recipe for Figma
tags: [clothing, shading, figma, recipe, skins]
date: 2026-10-25
---
# Classic clothing shading recipe for Figma

## Purpose
Exact layer steps to turn a flat comic suit into a shaded, seamed, muscled Shirt/Pants pair in Figma, answering the owner's 2026-10-25 note that the Figma designs were "too simple" (shading, seams, muscle highlights, material texture), while keeping the bold flat comic read he praised.

## Mechanism
Community Roblox designers shade on separate layers above flat colour: a soft darker pass along edges and sleeves, then a separate fold/wrinkle layer, then highlights where light hits (shoulders, chest) (DevForum Basic Shirt Tutorial; ScenicRose guide lists shading, highlights, noise and wrinkles as separate lessons). Comic colourists do the same in order: **flats > shadows > lights > line colour holds** (Clip Studio layer guide). We combine both: a comic flat base with *controlled* cel shadows and a little soft form, so it still reads as a printed comic suit at distance.

Light direction for all SMASH clothing: **top-front, slightly from the hero's right** (matches the Inked Steel UI shadow toward bottom-right and lobby top lights).

## Layer stack (bottom to top), per template frame
Work at 1x (585 x 559) with the [template component](09%20Classic%20clothing%20template%20anatomy.md). Each layer group is clipped to the region frames (put all layers inside a frame whose content is masked by a union of the region rectangles).

1. **00 Flats** (Normal, 100%). One solid fill per garment area: suit base, chest field, gloves, boots, belt print. Pixel-snap edges. No gradients.
2. **01 Form gradient** (Multiply, 10-20%). One linear gradient per face from white (top) to the base's shadow hue (bottom). Torso front: top 0% to bottom 100% Multiply. Limbs: each face darker toward the bottom and toward the back faces. This is the TF2-style value gradient, kept faint.
3. **02 Ambient occlusion edges** (Multiply, 25-40%). Soft inner shadow on each face: Figma Inner Shadow, X 0, Y 0, blur 10-16, spread 0, colour = shadow hue. Strongest at armpits (inner arm faces near the top), under the belt, crotch, behind knees (leg back faces).
4. **03 Cel shadows** (Multiply, 60-80%, hard edged). Vector shapes in the shadow hue (darker *and* hue-shifted: cool suits toward blue-violet, warm suits toward red-brown). Place: under pecs (a curved band across torso front ~45% down), the side of the torso away from the light, under the belt, cast shadow of the cape on the back, under the glove cuff and boot top. Keep 2 values only: base and one shadow.
5. **04 Muscle definition** (see [Muscle definition note](13%20Muscle%20definition%20on%20a%20blocky%20torso.md)). Thin shadow lines (1.5-2 px, Multiply 40-60%) plus matching 1 px highlight lines offset upward (Screen or Overlay 30-50%): pec split, ab grid (3 rows on torso front lower half, only on spandex heroes), deltoid curve on arm tops, quad split on thigh fronts.
6. **05 Folds** (Multiply 35-50% for valleys + Screen 25-35% for ridges). Only where cloth really bunches: elbows (inner arm face, middle), behind knees, waist under belt, trouser bottoms into boots. Use 2-3 tapered strokes per fold, never parallel railroad lines. See [Fabric folds](12%20Fabric%20folds%20and%20wrinkles%20on%20R6.md).
7. **06 Seams and piping** (Normal). Seam line 1.5 px dark (base shadow hue at 70%), with a 1 px highlight just beside it on the lit side; optional stitch dashes (dash 3, gap 2, 1 px) only on leather/denim. Piping between colour fields: 2-3 px darker band. See [Seams note](14%20Seams%20piping%20and%20panel%20lines.md).
8. **07 Highlights** (Screen or Linear Dodge (Plus) 30-60%). Soft highlights on top faces: shoulder tops (torso UP and arm tops), upper chest, top of each thigh, toe caps. Spec "pings" only on leather, metal or shiny spandex (small bright crescents).
9. **08 Material texture** (Overlay or Soft Light 5-12%). Fabric noise or weave tile, leather grain, chainmail dot tile. Mask so it fades near seams. See [Material texture cues](15%20Material%20texture%20cues%20in%202D.md).
10. **09 Ink edge** (Normal, 100%). 2 px ink (#050608 or a very dark hue of the area) on the outer boundary between major colour fields only (chest field outline, glove cuff, boot top). Not around every face edge. This gives the comic print look that matches Inked Steel.
11. **10 Colour holds/rim** (Screen 20-40%). Thin coloured light on the lit-side edges of the torso side faces and outer arm faces (rim light separating the hero from dark backgrounds, TF2-style).

Export: select the masked frame, export PNG 1x, verify 585 x 559 and transparent gaps (run the mask script if exporting via screenshot).

## Application to SMASH
- GL Batman: flats black + green field; cel shadows on green only (black stays flat with a cool #1A1D24 highlight on top faces); ink edge around the triangle; emblem is a 3D piece, not printed.
- OG Cap: stripes as flats; folds strongest in shirt tuck at the belt and at elbows; leather straps printed with stitch dashes; brown boots get toe highlight.
- OG Thor: discs printed as flats with a circular highlight crescent; chainmail tile on arms at 8%; boot bands with ink edges.

## Failure checklist
- [ ] Shading applied as one soft airbrush everywhere (muddy, "basic").
- [ ] Shadows grey or black instead of a hue-shifted dark.
- [ ] Cel shadow shapes that don't follow forms (random blobs).
- [ ] Texture overlay above 15% (reads as dirt at distance).
- [ ] Highlights on bottom faces or on the shadow side.
- [ ] Ink outline on every box edge (makes the body look like a cartoon box, not a suit).
- [ ] Seams/details crossing region gaps.
- [ ] Any text, number, logo.
- [ ] AI-look tell: perfect symmetric gradients with no cast shadows, no seams, no garment logic.

## Sources
- DevForum "Basic Shirt Tutorial", https://devforum.roblox.com/t/basic-shirt-tutorial/2882921 (read: darker colour on new layer, opacity 65, hardness 30, shade edges and arms, separate fold layer from reference photos). Community.
- DevForum ScenicRose guide, https://devforum.roblox.com/t/learning-to-design-2d-clothing-scenicrose/1330543 (read: noise, shading, highlights, wrinkles as separate steps; 585 x 559). Community.
- Clip Studio, "Layers for Comics: Coloring", https://tips.clip-studio.com/en-us/articles/3771 (read: flats, shadow correction layer, Screen/Add light layers, colour holds above line art). Vendor tutorial.
- Game Developer TF2 article, https://www.gamedeveloper.com/art/in-depth-how-valve-makes-art-to-enhance-gameplay (value gradient, rim light, warm/cool shadows). Secondary.

## Evidence limits
Opacity numbers are original starting values to tune by eye in a Studio capture; Figma blend modes do not perfectly match Photoshop. Figma screenshot exports may add a grey canvas (project note in the mask script).

## Next exercise
Apply this stack to OG Cap's Shirt, capture front/side/back in Studio, and compare with the flat version at 64 px and in the shop camera.

Related: [INDEX](INDEX.md) · [Cel versus soft shading](11%20Cel%20versus%20soft%20shading.md) · [Comic colouring pipeline](20%20Comic%20colouring%20pipeline%20for%20clothing.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
