---
title: Figma workflow for game UI to Roblox
tags: [ui, figma, workflow, pipeline]
date: 2026-10-25
---
# Figma workflow for game UI

## Purpose
A Figma file structure and export routine that produces consistent Inked Steel UI and imports cleanly into Roblox.

## Mechanism
- Figma components with variants keep states (default, hover, pressed, selected, disabled) together; editing the main component updates all instances (Figma-Unity guide).
- Figma exports PNG at 1x/2x/3x and SVG; Roblox needs PNG images.
- Figma has **no native 9-slice** (feature request open as of July 2025); plugins slice images into pieces, which complicates edits. So design 9-slice sources as single images with known border widths and set `SliceCenter` in Roblox.
- Roblox's guidance: a written style guide so everyone applies the same decisions. Variables/tokens enforce it.

## File structure
1. **Tokens page**: colour variables (Inked Steel palette), text styles (Oswald/Barlow roles), effect styles (ink shadow 4,5 blur 5 80%), spacing numbers.
2. **Materials page**: gunmetal plate, gold bevel, steel slab, halftone tile (8 px), paper caption; each as a component.
3. **Components page**: buttons, tags, cards, bars, medallions with variants; each built from materials; names match Roblox instance names.
4. **Screens page**: 1920 x 1080 and 844 x 390 (phone landscape) frames per screen using components only.
5. **Export page**: 9-slice sources at 2x with border guides and a note of border px; icons at 2x.

## Export and import routine
- Export each 9-slice source as one PNG (2x) and note its border widths in the exported image's own pixels (SliceCenter uses source-image pixels; use SliceScale to display 2x corners at 1x size).
- Upload images, record ids in `UI_IDS` (LoadingScreen182) per Inked Steel recipe.
- Build in Roblox with ImageLabel `ScaleType = Slice`; text as live TextLabels with UIStroke.
- Capture Studio at both frame sizes and compare against the Figma frame side by side.

## Failure checklist
- [ ] Hard-coded colours not bound to variables.
- [ ] Text baked into exported images.
- [ ] 9-slice sources with gradients that stretch badly across the centre.
- [ ] Phone frame never designed.
- [ ] Studio build not compared with Figma.
- [ ] AI-look tell: frames built from default Figma rectangles with default radius and default drop shadow.

## Sources
- Antigravity Lab, Figma to Unity game UI guide, https://antigravitylab.net/en/articles/integrations/figma-unity-game-ui-asset-guide (search summary: variants, export formats). Practitioner.
- Figma forum, "True 9-slice feature request", https://forum.figma.com/suggest-a-feature-11/true-9-slice-feature-request-43105 (search summary). Community.
- Roblox UI/UX design (style guide), https://create.roblox.com/docs/production/game-design/ui-ux-design. Official.
- Vault: `11 UI and UX/SMASH UI/UI direction - Inked Steel.md` build recipe; local skills `claude2figma:figma-style-binding`, `figma:figma-use` (tool guidance, not research).

## Evidence limits
Figma's 9-slice status may have changed since mid-2025. Workflow untested end to end in this session.

## Next exercise
Create the Tokens and Materials pages in the existing SMASH Figma file in an authorised session and export one 9-slice panel.

Related: [INDEX](INDEX.md) · [9-slice from Figma to Roblox](41%209-slice%20from%20Figma%20to%20Roblox.md) · [Inked Steel replacement components](31%20Inked%20Steel%20replacement%20components.md)
