---
title: "Move variants and on-card tooltips"
tags: [research, battlegrounds, genre, variants, ui, ability-cards, deep-dive]
date: 2026-10-25
---
# Move variants and on-card tooltips

**Purpose.** Show how the genre packs more moves into four buttons with context variants, and how it teaches them on the ability card. Read this before adding a second behaviour to any X/C/V ability.

## Mechanism, in my words
JJS abilities change with context, and the skill box shows a short tooltip at its bottom edge. The wiki lists the vocabulary:
- **Requirements:** TARGET (needs a nearby target), RAGDOLL (only on ragdolled targets), HIT (different if you're hit during the windup), HIT TWICE (different after landing twice on the same target), TOGGLE (press again to cancel without cooldown), 1/? (multi-stage).
- **Variants:** USE TWICE (double press), USE AGAIN (follow-up while the tooltip shows), USE THRICE (press during windup to raise a stat), SPECIAL (changes with the special), HOLD (charge; release timing may matter), DIRECTION (depends on last movement direction), TIME (a second phase when a timer on the card reaches zero).
Air variants are the most common: Vessel's Cursed Strikes becomes a dropkick in the air, Crushing Blow becomes an air dash grab.

TSB's KJ update added "moves with variants will now have an indication". So both leaders found that hidden variants confused players and fixed it with UI.

## Application to Smash Universe
- SMASH cards are colour-coded by type (blue ranged, red close up, green hold to aim) and the owner wants the exact existing card style kept, with only colour changes (2026-10-10).
- **Proposal:** a tiny caps tag in the card's bottom edge for variants, in the menu font (Oswald Bold), e.g. "AIR", "HOLD", "x2", "AGAIN". It adds information without changing the approved card layout; confirm with the owner before building.
- Good SMASH candidates for variants: flyers' abilities with an air version, Thor's hammer recall as USE AGAIN, Doctor Strange portals as TOGGLE.
- Limit: at most one variant per ability for launch; variants must be discoverable from the card alone.

## Failure checklist
- [ ] A variant exists that no card, tutorial or effect reveals.
- [ ] Variant tags change the approved card style beyond colour without owner sign-off.
- [ ] The air version of a move is far stronger than the ground version with no extra risk.
- [ ] USE AGAIN windows are invisible, so players miss them.

## Sources
- JJS combat tab, Moves & Variants tooltip table: https://jujutsu-shenanigans.fandom.com/wiki/Template:CombatTabs
- JJS Vessel (air variants, USE TWICE Black Flash): https://jujutsu-shenanigans.fandom.com/wiki/Vessel
- TSB KJ update ("moves with variants will now have an indication"): https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes
- SMASH: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (ability card colours, 2026-10-10), [Tutorial](../../SMASH%20Systems/Tutorial.md)

## Evidence limits
Tooltip list from the wiki; how players actually learn variants was not observed.

## Next exercise
Mock one SMASH card with an "AIR" tag in Figma (per UI rules) and show the owner the before/after side by side.

Related: [Track G index](INDEX.md) · [17 Attack tags](17%20Counter%20moves%20and%20attack-type%20tables.md) · [51 Kit patterns](51%20Character%20kit%20design%20patterns.md) · [E Skins Clothing UI](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md)
