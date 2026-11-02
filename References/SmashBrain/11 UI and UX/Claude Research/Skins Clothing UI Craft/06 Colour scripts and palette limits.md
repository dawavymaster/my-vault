---
title: Colour scripts and palette limits per hero
tags: [skins, colour, palette, art-direction]
date: 2026-10-25
---
# Colour scripts and palette limits

## Purpose
Keep each skin's palette small and intentional, and keep the roster distinct when eight skins stand side by side in the lobby (as in `all8_front.jpg`).

## Mechanism
- Valve split TF2's teams into warm palettes with angular, natural forms (RED) and cool palettes with orthogonal, industrial forms (BLU); colour was the first readability level.
- Riot uses bright saturated colour to mark importance (big threats), so saturation is a budget, not a default.
- Comic colourists start from flats: each region filled with one chosen colour that fits mood and time of day, before any rendering (Laura Martin's process as reported by Scholastic; flatter workflow on Wikipedia).
- A **colour script** in film is a strip of small frames showing the palette over time; for a roster, the equivalent is a strip of all skins at thumbnail size, checked together.

## Application to SMASH
Rules for each skin:
- **Max 3 hues + neutrals** (ink, skin tone, metal grey). A 4th hue only as a tiny accent (ring glow, eye lens).
- One **dominant** hue (50%+ of area), one **secondary** (20-35%), one **accent** (under 10%).
- Shadows are darker *and* shifted in hue (toward blue/violet for cool suits, toward red-brown for warm suits) rather than grey; TF2's "never fully black" shadows support this.
- Keep the roster strip distinct: lay all skins of a batch side by side at 64 px tall. If two read the same (two blue-red Supermen: KC Superman and the base Superman), change the secondary hue or value pattern of one (KC: darker navy, black-red S shield shape, grey temples in hair).

Palette starting points (to be checked against references, not final):
| Skin | Dominant | Secondary | Accent |
|---|---|---|---|
| GL Batman | ink black #101216 | lantern green #1FCB6B | white lenses |
| OG Cap | navy #1E3A8A | flag red #C8102E / white | brown leather #6B4226 |
| Superman-Prime | gold #F5C542 | amber #B8860B | ink outline, white star sparkles (VFX) |
| KC Superman | mid-dark blue suit | red cape + red S field | black S shapes, black belt, gold buckle |
| OG Thor | black chest plate + blue trunks | light-blue discs, skin-tone bare arms | red cape/wristbands, yellow belt and boot bands |

(KC and OG Thor rows corrected after opening `05 Models and Materials/References/skins-batch2-20261025/KingdomComeSuperman.png` and `OGThor.png`.)

## Failure checklist
- [ ] More than three hues of similar saturation.
- [ ] Neutral grey shadows on a saturated suit (looks dirty).
- [ ] Neon/cyan accent appearing in a non-cyan hero (the rejected cyan collar).
- [ ] Two roster skins identical at thumbnail size.
- [ ] AI-look tell: purple-blue gradient or cyan-on-dark glow applied by default.

## Sources
- Game Developer TF2 article, https://www.gamedeveloper.com/art/in-depth-how-valve-makes-art-to-enhance-gameplay; NPAR slides excerpt, https://cdn.fastly.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2_Slides.pdf. Secondary/excerpt.
- Riot clarity article, https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/. Official.
- Wikipedia "Flatter", https://en.wikipedia.org/wiki/Flatter and Scholastic interview with Laura Martin, https://art.scholastic.com/pages/archives/articles/coloring-comics.html (search summaries). Secondary.
- Impeccable anti-patterns (AI colour palette), https://mintlify.wiki/pbakaus/impeccable/concepts/anti-patterns. Community/practitioner.

## Evidence limits
Hex values are starting points from the project palette and general hero colours; they must be matched to the owner's reference images in `91 Shared References/Reference Collections/Skins batch 2 references.md`.

## Next exercise
Build a Figma "roster strip" frame with every current skin at 64 px and mark pairs that collide.

Related: [INDEX](INDEX.md) · [Value grouping](05%20Value%20grouping%20and%20value%20gradient.md) · [Comic colouring pipeline](20%20Comic%20colouring%20pipeline%20for%20clothing.md)
