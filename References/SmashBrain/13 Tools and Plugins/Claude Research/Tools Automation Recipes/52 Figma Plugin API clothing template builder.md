---
title: "Figma Plugin API clothing template builder"
tags: [tools, figma, clothing, plugin-api, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Figma Plugin API clothing template builder

## Purpose
Generate the Roblox classic Shirt and Pants template (585×559) in Figma by script, with named per-panel frames, so shading passes can target panels by name, and export a PNG that drops straight into the installer's IMAGES table. It builds on the Skins327 scripts that already work.

## Mechanism
- **Template geometry** (from the official classic clothing doc and the local prelude):
  - large squares 128×128: torso front and back;
  - tall rectangles 64×128: torso sides and all limb sides;
  - wide 128×64: torso top and bottom;
  - small 64×64: limb top and bottom.

  Panel positions used by the project:
  - torso F(231,74), B(427,74), R(165,74), L(361,74), U(231,8), D(231,204);
  - right limb L(19,355), B(85,355), R(151,355), F(217,355), U(217,289), D(217,485);
  - left limb F(308,355), L(374,355), B(440,355), R(506,355), U(308,289), D(308,485).
- **Orientation:** faces are seen from outside with up as up. On the torso front, image-left is the character's right.
- **Plugin API pieces:**
  - `figma.createFrame()` with `resize`, `clipsContent = true` and `fills = []`;
  - `createRectangle`, `createEllipse`, and `createVector` with `vectorPaths` for custom shapes;
  - solid and gradient paints with colours from 0 to 1;
  - `node.exportAsync({format: 'PNG', constraint: {type: 'SCALE', value: 1}})` returns a Uint8Array;
  - `figma.base64Encode(bytes)` to return it as text.

  `exportAsync` defaults to PNG at 1× when there are no settings. Exactly 1× keeps 585×559.

## Recipe
```js
// use_figma (load figma-use first). Builds an empty template with named panels; returns ids.
const page = figma.currentPage;
const right = Math.max(0, ...page.children.map(n => n.x + n.width)) + 200;
const T = figma.createFrame(); T.name = "Shirt_SKINID"; T.resize(585, 559); T.x = right; T.y = 0; T.fills = []; T.clipsContent = true;
const P = {TorsoFront:[231,74,128,128], TorsoBack:[427,74,128,128], TorsoRight:[165,74,64,128], TorsoLeft:[361,74,64,128],
  TorsoUp:[231,8,128,64], TorsoDown:[231,204,128,64],
  RInner:[19,355,64,128], RBack:[85,355,64,128], ROuter:[151,355,64,128], RFront:[217,355,64,128], RUp:[217,289,64,64], RDown:[217,485,64,64],
  LFront:[308,355,64,128], LOuter:[374,355,64,128], LBack:[440,355,64,128], LInner:[506,355,64,128], LUp:[308,289,64,64], LDown:[308,485,64,64]};
const ids = [T.id];
for (const [name, [x, y, w, h]] of Object.entries(P)) {
  const f = figma.createFrame(); f.name = name; f.resize(w, h); f.x = x; f.y = y; f.clipsContent = true;
  f.fills = [{type: "SOLID", color: {r: 0.12, g: 0.12, b: 0.14}}]; T.appendChild(f); ids.push(f.id);
}
return {createdNodeIds: ids, frame: T.id};
```
Export in a later call, passing the id as a string literal:
```js
const T = await figma.getNodeByIdAsync("12:345");
const bytes = await T.exportAsync({format: "PNG", constraint: {type: "SCALE", value: 1}});
return {name: T.name, w: T.width, h: T.height, b64: figma.base64Encode(bytes)};
```
Decode the base64 on the PC (`base64.b64decode`), write `tex/shirt.png`, and run the [validator](56%20PIL%20clothing%20template%20validator%20and%20seam%20report.md).

## Applying it to SMASH
- **The owner's 2026-10-25 feedback:** the designs are too simple, needing shading, seams, muscle highlights and material texture. `figma_detail.js` already layers pec and ab soft gradients, edge shadows, knit hatch, stitched seams and grain speckle per panel. Run it after the base flat colours. The [E track shading recipe](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/10%20Classic%20clothing%20shading%20recipe%20for%20Figma.md) holds the art direction.
- **Seam continuity:** where panels meet on the body (torso front's right edge against the torso left side, and so on), the colours must match. The validator's seam report measures it.
- **No text, no logos with words.** Emblems are shapes.
- **Large base64 returns:** a 585×559 PNG is usually well under 1 MB. If a return fails for size, export each panel separately.

## Failure checklist
- Export scale other than 1, so the size is wrong and the upload rejected or blurry.
- Panels misplaced by a pixel, so seams show skin colour.
- Front and back or left and right swapped. Use the orientation rule above.
- Text on clothing.
- Gradients that bleed outside panels (`clipsContent` false).
- The template frame left at (0, 0) over other work.

## Sources
- [Classic clothing](https://create.roblox.com/docs/avatar/classic-clothing): raw read 2026-10-25, covering panel shapes and sizes and the template download.
- Local `figma_prelude.js` (panel coordinates and orientation comments) and `figma_detail.js` (detail pass), read 2026-10-25.
- Figma Plugin API pages, fetched 2026-10-25:
  - [exportAsync](https://developers.figma.com/docs/plugins/api/properties/nodes-exportasync/): the default is PNG at 1×;
  - [ExportSettings](https://developers.figma.com/docs/plugins/api/ExportSettings/): constraint SCALE, WIDTH, HEIGHT;
  - [createImage](https://developers.figma.com/docs/plugins/api/properties/figma-createimage/): PNG, JPEG or GIF, up to 4096 px.
- [E09 template anatomy](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/09%20Classic%20clothing%20template%20anatomy.md).

## Evidence limits
The base-template script is new and untested. The prelude and detail scripts have been run by earlier sessions. `getNodeByIdAsync` is the async getter that dynamic-page documents need, according to the skill's guidance on async APIs.

## Next exercise
Build one empty template with the recipe, export it, and run the validator. It should report "TorsoFront 100% painted" and so on for all 18 panels.

Related: [Track P index](INDEX.md) · [51 session](51%20Figma%20MCP%20session%20recipe.md) · [56 validator](56%20PIL%20clothing%20template%20validator%20and%20seam%20report.md) · [E10 shading](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/10%20Classic%20clothing%20shading%20recipe%20for%20Figma.md)
