---
title: Skin and UI review rubric
tags: [review, acceptance, skins, ui, rubric]
date: 2026-10-25
---
# Skin and UI review rubric

## Purpose
One acceptance sheet a reviewer fills with evidence before anything reaches the owner. It merges this track's checklists and the vault's reference-first visual acceptance rule (no completion claim from code or self-score).

## Mechanism
Riot balances skins so no discipline overflows clarity and requires skins to be at least as clear as base; Blizzard playtests concepts and drops features that confuse roles; Strive's team rebuilt its HUD after beta feedback. Professional teams gate visual work with explicit criteria and independent review. Each criterion below needs an image path as proof; "not checked" is allowed but must be reported.

## Skin rubric (each: pass / fail / not checked + evidence path)
1. Reference packet opened and listed (paths).
2. Identity: base cowl/hair/cape/props kept; silhouette identifies hero (silhouette capture).
3. Construction: no limb/torso shells; 3D pieces each justified (list).
4. Value: three groups in greyscale; brightest/highest contrast at chest (greyscale capture).
5. 64 px read: hero + skin nameable (thumbnail).
6. Palette: max 3 hues + neutrals; no off-palette collar/accent.
7. Clothing craft: shading layers present (flats, cel shadow, folds, seams, highlights, light texture); seams aligned across faces (360 capture).
8. Materials read differently (cloth/leather/metal) where relevant.
9. No text/letters/logos/QR-like patterns.
10. Hair: real catalog asset id, fits R6 head front/side/back.
11. Backgrounds: lobby, sky map, dark map captures.
12. Shop camera capture (owner's first view).
13. Reference side-by-side.
14. Glow/VFX (if any): non-mesh, doesn't flatten values, checked at normal speed.

## UI rubric
1. Owner refs and Inked Steel note opened.
2. Anti-AI checklist (note 29): every line passes.
3. One focal element per screen; hierarchy by size.
4. Tokens: palette, type roles, ink outline, soft bottom-right shadow.
5. Corners: cut/slant/square; no thin outline strokes; no glints.
6. States: default/hover/selected/pressed/disabled designed.
7. Text live (not baked), readable at phone size; numbers stable when changing.
8. Safe areas: no overlap with core UI, notch, bottom nav; phone capture.
9. 9-slice crisp at three sizes.
10. Motion at normal speed: timings per note 38, no bounce on ordinary panels.
11. No debug text, no duplicate info.
12. Figma vs Studio side-by-side differences listed.

## Report format
"Inspected: <paths and views>. Passed: <ids>. Failed: <ids + fix>. Not checked: <ids + why>. Remaining defects: <list>." No scores, no "perfect".

## Application to SMASH
Mandatory for batch-2 skins and the four owner-named UI offenders before the owner sees them.

## Failure checklist
- [ ] Rubric filled from memory without images.
- [ ] Reviewer is the designer.
- [ ] "Not checked" hidden.

## Sources
- Riot clarity article, https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/. Official.
- Blizzard concept-artist account, https://devtrackers.gg/overwatch/p/004a3f0d-what-it-s-like-to-work-on-overwatch-as-a-concept-artist. Official text via tracker.
- EventHubs Strive UI, https://eventhubs.com/news/2020/jun/02/our-team-discussing-critical-user-interface-issues-create-finalized-design-guilty-gear-strive-developers-address-concerns-ui. Press.
- Vault: `14 Studio Production/Workflows/Reference-first creation and visual acceptance.md`; CLAUDE.md visual acceptance section.

## Evidence limits
Rubric is new and unused; expect revisions after first use.

## Next exercise
Fill the skin rubric for the current (rejected) shell GL Batman to calibrate: it should fail 2, 3, 4 and 6.

Related: [INDEX](INDEX.md) · [Readability at distance test protocol](17%20Readability%20at%20distance%20test%20protocol.md) · [UI anti-AI-look checklist](29%20UI%20anti-AI-look%20checklist.md) · [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
