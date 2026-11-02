---
title: Asymmetry, composition and hierarchy in menus
tags: [ui, layout, composition, hierarchy]
date: 2026-10-25
---
# Asymmetry, composition and hierarchy

## Purpose
Lay out SMASH screens so they look composed (like the owner's references and Persona 5) rather than centred grids of identical cards.

## Mechanism
- Hierarchy of information: show what the player needs first; vary size to signal importance (Roblox's guidance; Dragon Adventures' top bundle is larger with more padding).
- Persona 5 battle: core actions around the active character, secondary info pushed to corners in tiers (core, supportive, extraneous).
- AI-look critiques: identical card grids, centring everything and uniform spacing are the most common generated layouts; fix with size variety, asymmetry, left alignment and rhythm.
- The owner's daily rewards reference is asymmetric: Day 7 is a double-height feature card on the right; the title is left-aligned with a streak tag beside it.

## Application to SMASH
- **Shop**: featured skin large on the left (2 columns wide), smaller daily items right, pack card distinct; Get Credits visible without scrolling (Inked Steel audit).
- **Heroes**: list left, big hero render centre-right breaking the panel edge, abilities as colour-coded cards under it; fill the 60% empty detail panel.
- **Collection**: tiles in the suit's colour (not grey), hero name once as a group header.
- **Profile**: one big stat (wins/KOs) + smaller supporting stats, no empty boxes.
- Spacing scale: 4 / 8 / 16 / 24 / 40 px; tight inside groups, wide between groups.
- Break the frame once per screen (a render or starburst overlapping a panel edge) for energy.

## Failure checklist
- [ ] All cards identical size.
- [ ] Everything centred on the screen axis.
- [ ] One spacing value everywhere.
- [ ] No focal element.
- [ ] Repeated labels (hero name on every tile).
- [ ] AI-look tell: three equal feature cards in a row with icon + title + text.

## Sources
- Roblox UI/UX design, https://create.roblox.com/docs/production/game-design/ui-ux-design (read). Official.
- Mechanics of Magic Persona 5 analysis, https://mechanicsofmagic.com/2022/04/23/visual-design-of-games-persona-5/ (read). Analysis blog.
- Impeccable anti-patterns, https://mintlify.wiki/pbakaus/impeccable/concepts/anti-patterns (read). Practitioner.
- Owner reference `11 UI and UX/SMASH UI/refs/ref-daily-rewards.webp` (opened); Inked Steel audit table.

## Evidence limits
Layout suggestions are proposals; screen code was not opened in this track.

## Next exercise
Thumbnail-sketch three Shop layouts in Figma at 25% scale and pick by squint test for a single focal point.

Related: [INDEX](INDEX.md) · [What makes game UI look authored](30%20What%20makes%20game%20UI%20look%20authored.md) · [Typography](32%20Typography%20for%20game%20UI.md)
