---
title: "Rarity is a collection tier, not a power tier"
tags: [research, design, monetization, roster, rarity]
date: 2026-10-25
status: research-complete-implementation-false
---
# Rarity is a collection tier, not a power tier

**Purpose.** Keep SMASH's Common-to-Mythical rarity system from turning combat into pay-to-win, while keeping the excitement of rare pulls.

## Mechanism
Two ideas meet here:
- **Fairness of locked-in choices** ([01](01%20Balance%20means%20viable%20options%20and%20fair%20starting%20picks.md)): if starting choices differ in power, equally skilled players do not have equal chances.
- **Expression versus enhancement** (Roblox Monetization foundations): purchasable items are either *enhancement* (better capability) or *expression* (personalisation). Expression items keep competition fair; enhancement items in PvP shift results toward spenders.

A hero locked behind a random paid pack is a gameplay unlock bought with chance. If rare heroes are also stronger, rarity becomes an enhancement purchase.

## Application to Smash Universe
Current facts ([Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)):
- Rarity colours: Common blue, Uncommon green, Rare purple, Legendary gold, Mythical red, Special white (Superboy-Prime).
- Pack odds: Common 50 / Uncommon 25 / Rare 14 / Legendary 8 / Mythical 3. Commons (Spider-Man, Batman, Green Arrow) are free; others come from packs.
- Bots roll Legendary 1%, Mythical 0.4% and Darkseid 0.1% ([Arena AI](../../SMASH%20Systems/Arena%20AI.md)).

Proposed principle: **rarity may mean spectacle, never strength.** A Mythical can have the biggest cinematic, longer reveal, special effects and voice lines; its combat numbers sit in the same band as everyone's. Concretely:
- The balance spreadsheet's RARITY SKEW flag compares average results by rarity each month ([27](27%20Balance%20spreadsheet%20template.md)).
- If a Mythical is strong, nerf it like any hero; do not protect it because it was expensive to pull.
- Rarity should come from fame, design complexity or cinematic cost, not from kit power.
- Hero cards show heart and fist numbers (owner UI rule). Those displayed stats must not create the impression that rarer = stronger unless it is true; if they show a hero's health and damage, keep rarity out of the numbers.

## Failure checklist
- [ ] Average win rate rises with rarity tier.
- [ ] Mythical heroes have more health or damage by design.
- [ ] Card stats are inflated for rare heroes for marketing.
- [ ] Free Commons are the weakest heroes.
- [ ] Players describe rare heroes as "must pull" for competitive reasons.

## Sources
- Roblox, Monetization foundations (durable vs consumable; enhancement vs expression): https://create.roblox.com/docs/production/game-design/monetization-foundations. Read in full.
- Sirlin Part 1 (fairness of starting options): https://www.sirlin.net/articles/balancing-multiplayer-games-part-1-definitions.
- Local: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Cosmetic value without competitive pressure](../../Development%20Studies/Economy%20and%20progression/Cosmetic%20value%20without%20competitive%20pressure.md).

## Evidence limits
Whether current rare heroes are stronger has not been measured. The card heart/fist numbers' meaning was not checked against code.

## Next exercise
List each released hero's rarity next to its health and main damage values (read-only from config) and check for a rarity trend.

Related: [Track L index](INDEX.md) · [28 Power creep](28%20Power%20creep%20and%20the%20new-hero%20launch%20window.md) · [51 Character Pack audit](51%20Character%20Pack%20paid%20random%20item%20audit.md) · [21 Correlation traps](21%20Correlation%20traps%20in%20hero%20statistics.md)
