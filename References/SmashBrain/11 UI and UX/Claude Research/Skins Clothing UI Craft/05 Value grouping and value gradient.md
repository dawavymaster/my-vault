---
title: Value grouping and value gradient for suits
tags: [skins, value, colour, readability]
date: 2026-10-25
---
# Value grouping and value gradient

## Purpose
Give a concrete way to check that a suit reads in greyscale, which is the most common failure of white, gold and all-black skins.

## Mechanism
- Shapes of similar value group together visually regardless of position; touching shapes of similar value merge into one mass (GVSU design principles).
- Painters plan a small number of value families, for example two shadow values and three light values, and keep the families clearly apart; mid values act as bridges (Proko value-group exercise).
- Squinting, flipping and shrinking reveal merged or floating shapes.
- Valve's TF2 work adds a vertical gradient: dark at the feet, lightest and most contrasting at the chest.

For a suit this means: decide **three value groups** for the front view, give each a share of the area, and make sure the emblem sits where the light and dark groups meet.

## Application to SMASH
Recipe (Figma): duplicate the finished Shirt/Pants frame, add a top layer filled black with blend mode **Saturation** (or **Color** with grey) to see greyscale. Check:
- Dark group 40-60%, mid 20-40%, light 10-25% is a good starting split for heroic suits (original guideline, not a sourced number).
- Luminance gap between groups at least ~20 points on a 0-100 scale (original guideline).

Hero notes:
- **White Lantern Superman / Lantern Corps 115**: almost all light group. Add a mid group (pale grey-blue panels, darker side seams, a cool shadow band down the sides of the torso and inner legs) and a small dark accent (belt, boot soles, emblem ring).
- **Superman-Prime**: gold suit reads as one light mass in `glbatman_prime_kc_close.jpg`. Plan deep amber (#8E6A12 range) for side panels and under-belt, mid gold for the main field, and reserve the brightest gold for the chest emblem plate.
- **Green Lantern Batman**: black dark group, mid green chest field, light group only on the emblem and eye lenses.

## Failure checklist
- [ ] Greyscale shows one blob (white, gold or black suits).
- [ ] Emblem the same value as the field around it.
- [ ] Lightest value at the boots.
- [ ] Glow VFX making the light group cover the whole body.
- [ ] AI-look tell: every surface given the same top-light gradient so there are 50 values but no groups.

## Sources
- GVSU, "Value structure", https://faculty.gvsu.edu/KEISTERD/design_principles_art/value_structure.html (search summary: similar values group; touching shapes merge). Educational.
- Proko, "Project - Designing Value Groups", https://www.proko.com/course-lesson/project-designing-value-groups/comments (search summary: 2 dark + 3 light values, squint/flip tests). Paid course page, partial.
- Game Developer TF2 article, https://www.gamedeveloper.com/art/in-depth-how-valve-makes-art-to-enhance-gameplay (value gradient). Secondary.

## Evidence limits
Percentages and the 20-point gap are original working guidelines, not studio data. Roblox lighting and ColorCorrection in the lobby shift values; always check in a Studio capture, not only Figma.

## Next exercise
Greyscale `lantern_style_reference_previews.jpg` and rank the five skins by value separation.

Related: [INDEX](INDEX.md) · [Colour scripts and palette limits](06%20Colour%20scripts%20and%20palette%20limits.md) · [Glow and metallic suits](21%20Glow%20metallic%20and%20special%20suits.md)
