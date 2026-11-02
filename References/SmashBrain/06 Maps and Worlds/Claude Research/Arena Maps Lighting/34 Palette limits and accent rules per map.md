---
title: Palette limits and accent rules per map
tags: [maps, palette, colour, art-direction, research, track-n]
date: 2026-10-25
---
# Palette limits and accent rules per map

## Purpose
Turn the owner's repeated "too much colour" feedback into a rule you can measure. Each map gets a limited palette with an explicit accent budget, and SMASH's colour codes (rarity colours, ability-card types, hero signature hues) never clash with the environment.

## Mechanism (own words)
**Meaning comes from convention, not psychology.** The Level Design Book calls universal "colour psychology" unreliable: colours mean things in games because of genre convention and the game's own systems, not because red is innately "danger". So a game should define its own colour meanings and protect them.

**Hero props and readability.** The book's environment-art chapter has two relevant points:
- Hero props or landmarks anchor important places and support callouts; don't lavish effort on unimportant props.
- As detail is added, a level gets noisy. Readability is about making the game state legible, and busy art hurts fast games. Its example is a Counter-Strike map changed from dark and high-contrast to brighter and evenly shaded.

**Readability in practice.** Valorant uses colour to separate areas (a yellow container on one site) while keeping values calm. Duvall Drive limited its material palette deliberately (craftsman style) so a few texture sets could be reused across many assets, which kept budgets down.

## Application to Smash Universe
**Colours SMASH has already given meaning (protect them):**

| Colour | Meaning in SMASH |
|---|---|
| Blue | ranged card, Common rarity |
| Red | close-up card, Mythical rarity |
| Green | hold-and-release card, Uncommon rarity |
| Purple | Rare rarity |
| Gold | Legendary rarity |
| White | Special rarity |

Hero signature hues: Superman red/blue, Green Lantern green, speedster trail colours (Reverse-Flash red, A-Train blue).

**Rules (proposal):**
1. **60-30-10 budget per gameplay screenshot:**
   - 60 % base family (the map's material colour, low saturation);
   - 30 % secondary (shadow, sky, neutral stone or metal);
   - at most 10 % accent, and in the fight band at most 5 %.
   Kahndaq's owner feedback effectively sets the accent at "a few key pieces".
2. **Accent placement:** above 8 studs or at the edges of pockets: banners, signs, roofs, trims. Never on the floor where fighters stand.
3. **Hazard and interactable colour:** pick one environmental "warning" language per game that hero VFX never use. For example, dull hazard orange with diagonal stripes, used only for hazards ([11](11%20Stage%20hazards%20that%20stay%20fair.md)).
4. **Keep green ambiguity away from GL:** large saturated green emissive areas (neon, slime) clash with Green Lantern's constructs. Keep map neon green muted or absent.
5. **Per-map palette card:** 5 to 7 swatches with hex values, kept in each map's style note (28 to 32). Builders and MaterialVariant colours sample only from it.
6. **Measure:** bucket screenshot pixels by saturation. Pixels above 45 % saturation outside heroes and VFX should be under about 10 % of the frame.

## Failure checklist
- [ ] Saturated ground decoration.
- [ ] Map neon in a hero's signature hue covering large areas.
- [ ] Hazards coloured like ability VFX.
- [ ] More than 7 distinct material colours in one pocket.
- [ ] Rarity colours (gold, purple) used decoratively near UI-heavy spaces such as the shop or lobby, which muddles their meaning.

## Sources (what was read)
- The Level Design Book: [Shape and color psychology](https://book.leveldesignbook.com/process/env-art/psychology) (read) and [Environment Art](https://book.leveldesignbook.com/process/env-art) (readability, hero props).
- Riot, [The Art of VALORANT Map Environments](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/).
- Roblox, [Materialize the world (Mystery of Duvall Drive)](https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/materialize-the-world): planned material reuse.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (rarity colours, card colours, Kahndaq colour feedback).

## Evidence limits
- The 60-30-10 split is a common art heuristic presented here as a proposal, not a sourced rule. The thresholds need testing on SMASH screenshots.

## Next exercise
Write palette cards (hex values) for Metropolis, Gotham and Kahndaq from current screenshots. Measure the accent percentage and compare with this budget.

Related: [27 Art direction pillars](27%20Art%20direction%20pillars%20for%20a%20superhero%20arena%20roster.md) · [33 Value structure](33%20Value%20structure%20fighter%20versus%20background.md) · [32 Kahndaq desert art direction](32%20Kahndaq%20desert%20art%20direction.md) · [INDEX](INDEX.md)
