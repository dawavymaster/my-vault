---
title: Readability at distance test protocol
tags: [skins, testing, readability, acceptance]
date: 2026-10-25
---
# Readability at distance test protocol

## Purpose
A repeatable visual test for skins that replaces "looks good to me" with named views and sizes, in line with the vault's reference-first visual acceptance workflow.

## Mechanism
Studios test readability early, before detail (Rocketbrush, Riot artist zooming out), and test skins on every map (Riot). Squinting, flipping and shrinking reveal merged shapes (Proko). Riot also requires skins to be at least as clear as the base. Combining these gives a short ladder of tests.

## Protocol
Capture in Studio (never only Figma):
1. **Silhouette**: front and 3/4, character filled black on white. Identify the hero? (yes/no)
2. **Greyscale**: lobby capture with saturation 0 (ColorCorrection Saturation -1 in a private test place). Three value groups visible?
3. **64 px**: shrink the front capture to 64 px tall. Can you name hero + skin? Is the chest the focal point?
4. **Gameplay distance**: third-person camera at typical fighting distance, back and side views (players mostly see the back).
5. **Background test**: lobby (navy/gold Hall of Justice), Metropolis rooftop (sky blue), and a dark map. Does the skin separate?
6. **Shop shot**: exactly the shop camera the owner saw (`owner_glbatman_shop.png` framing). First impression must sell the fantasy.
7. **Base comparison**: side by side with the base hero and the other skins of the batch at the same size.
8. **Reference comparison**: side by side with the owner's reference image.
Record each answer in the skin's note with the capture paths.

## Application to SMASH
Run on all five batch-2 skins after each Figma revision. The Prime capture in `glbatman_prime_kc_close.jpg` would fail test 2 (one value mass) and test 5 on the sky background.

## Failure checklist
- [ ] Only a front view checked.
- [ ] Only Figma artboards checked, not Studio lighting.
- [ ] Shop camera not checked (the owner's first view).
- [ ] Captures not saved or not linked in the note.
- [ ] Claimed "pass" on a self-score without the images.

## Sources
- Riot clarity article, https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ (skins clear on every map; at least as clear as base). Official.
- Rocketbrush shape-language blog (search summary: test readability early), https://rocketbrush.com/blog/shape-language-in-game-character-design-how-to-make-characters-readable-and-consistent. Vendor blog, lead.
- Proko value groups (squint/flip), https://www.proko.com/course-lesson/project-designing-value-groups/comments. Partial.
- Vault: `14 Studio Production/Workflows/Reference-first creation and visual acceptance.md` (required by CLAUDE.md).

## Evidence limits
The 64 px threshold is an original working choice approximating a character at fighting distance on a phone screen; measure the real on-screen height in a later capture.

## Next exercise
Measure the pixel height of a character at normal fight distance on a 1920 x 1080 and a phone-sized capture, and replace 64 px with the measured value.

Related: [INDEX](INDEX.md) · [Skin and UI review rubric](44%20Skin%20and%20UI%20review%20rubric.md) · [Value grouping](05%20Value%20grouping%20and%20value%20gradient.md)
