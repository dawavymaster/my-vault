---
title: Detail distribution and resting areas
tags: [skins, detail, composition, readability]
date: 2026-10-25
---
# Detail distribution and resting areas

## Purpose
Answer the owner's "too simple" complaint without swinging to clutter: where to add shading, seams and muscle lines so the suit looks rich but still reads.

## Mechanism
A Riot 3D artist puts it bluntly: detail everywhere is the same as no detail. Concentrate detail where you want attention, leave quiet "resting" areas, mix high and low density, and make sure details support the silhouette. TF2 concentrated detail on the chest; Blizzard keeps fine detail for close range.

## Application to SMASH
Density map for a Shirt/Pants pair (front view):
| Zone | Density | What goes there |
|---|---|---|
| Torso front, upper half | High | emblem field, pec lines, collar seam, panel piping |
| Belt line | High | belt (3D) + printed shadow under belt |
| Torso sides/back | Medium | side panels, spine seam, cape shadow band |
| Upper arms | Low-medium | shoulder seam, one deltoid highlight |
| Forearms/gloves | Medium | glove cuff shape (a strong shape, not texture) |
| Thighs | Low | one quad highlight, side seam |
| Shins/boots | Medium-low | boot top shape; boots darker per value gradient |

Rule of three tiers: big shapes (colour fields) > medium (seams, cuffs, belt) > small (stitching, texture noise). Each tier is about one third the size of the one above, and small detail never crosses big shape edges.

## Failure checklist
- [ ] Noise or fabric texture at the same strength over every face.
- [ ] Stitches visible at 64 px (too strong) or invisible in the shop close-up (too weak).
- [ ] The back is blank (players see your back most in third person!).
- [ ] Muscles drawn on the arms as strongly as on the chest.
- [ ] AI-look tell: decorative lines that don't follow any garment logic (seams that go nowhere).

## Sources
- 80.lv Riot artist interview, https://80.lv/articles/character-design-shape-language-and-readability/ (read: detail placement, resting areas). Secondary interview.
- Game Developer TF2 article, https://www.gamedeveloper.com/art/in-depth-how-valve-makes-art-to-enhance-gameplay. Secondary.
- Blizzard concept artist account, https://devtrackers.gg/overwatch/p/004a3f0d-what-it-s-like-to-work-on-overwatch-as-a-concept-artist. Official text via tracker.

## Evidence limits
The density table is an original adaptation. Third-person cameras in SMASH show the back most of the time, which none of the sources address directly.

## Next exercise
Paint a density heat map over the 585 x 559 template for OG Cap before detailing.

Related: [INDEX](INDEX.md) · [Classic clothing shading recipe](10%20Classic%20clothing%20shading%20recipe%20for%20Figma.md) · [Seams and panel lines](14%20Seams%20piping%20and%20panel%20lines.md)
