---
title: "Direct purchase priced by expected value"
tags: [research, monetization, economy, expected-value]
date: 2026-10-25
status: research-complete-implementation-false
---
# Direct purchase priced by expected value

**Purpose.** Give SMASH a deterministic way to get a specific hero, priced with expected-value arithmetic, so restricted players have a legal path and everyone has an honest alternative to gambling for a favourite.

## Mechanism
- **Expected value (EV)**: the sum of each outcome's value times its probability. Roblox's Balance virtual economies page uses it to estimate currency flows (the Feline Fishing Fun example: 10G x 70% + 20G x 20% + 30G x 10% = 14G per cast).
- **Paid random items policy**, treatment 3 for restricted players: sell specific outcomes directly, priced by expected value. Its example: a 10 Robux box with a 5% chance at a rare sword could sell that sword directly for 200 Robux (price divided by probability).
- Price-over-probability is a **ceiling**: it ignores the other items you also receive while trying, so it overstates fair value.

## Application to Smash Universe
Inputs ([Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)): pack 1,750 Credits; Credits at the base Robux rate 2,500 per 99 R$ (25.3 Credits per R$; best value 32,000 per 999 R$ = 32.0 per R$). One pack is about 69 R$ at the base rate.

For a specific hero in a tier with probability P_tier shared by k heroes, the per-pack chance is p = P_tier / k.

| Tier | P_tier | If k = | p per pack | Ceiling (1,750 / p) in Credits |
| --- | --- | --- | --- | --- |
| Rare | 14% | 15 | 0.93% | about 187,500 |
| Legendary | 8% | 10 | 0.8% | about 218,750 |
| Mythical | 3% | 5 | 0.6% | about 291,700 |

(k values are illustrative; read real tier sizes from Shop192.) The ceilings show that chasing one specific hero through packs is extremely expensive; packs are good for "something new", poor for "the one I want".

Proposal: a **Hero Store** tab where any released hero can be bought directly with Credits at fixed prices per rarity, set well below the ceiling (owner decides; for scale, a few packs' worth for Rare up to perhaps 6-10 packs' worth for Mythical), shown next to the pack odds. Benefits:
- legal path for `ArePaidRandomItemsRestricted` players ([51](51%20Character%20Pack%20paid%20random%20item%20audit.md));
- removes "gamble for your main" frustration;
- a Credits sink for veterans ([43](43%20Economy%20events%20for%20Credits%20sources%20and%20sinks.md));
- packs keep their excitement and better average value per new hero early in a collection.
Check with the free-player pace ([35](35%20Hero%20unlock%20pacing%20and%20the%20free%20roster.md)): at roughly 1,400 Credits per active day, a 10-pack Mythical (17,500) is about two weeks of play.

## Failure checklist
- [ ] Direct prices set at the ceiling, making them pointless.
- [ ] Direct purchase exists only for restricted players, hidden from others (looks like a trap for everyone else).
- [ ] Rarity tier sizes changed (new heroes) without re-pricing.
- [ ] Direct price cheaper than the expected cost of a new hero from packs early on (packs die).
- [ ] Prices quoted in Robux equivalents in UI in a confusing way ([60](60%20Dark%20patterns%20to%20refuse.md)).

## Sources
- Roblox, Balance virtual economies (EV calculations): https://create.roblox.com/docs/production/game-design/balance-virtual-economies. Read in full.
- Roblox, Paid random items policy (direct purchase priced by EV; 10 R$ / 5% / 200 R$ example): https://create.roblox.com/docs/production/monetization/paid-random-items (summary of full page).
- Ian Schreiber, Game Balance Concepts Level 3 (cost curves): https://gamebalanceconcepts.wordpress.com/2010/07/21/level-3-transitive-mechanics-and-cost-curves/ (framing).
- Local: as listed, plus [Bundle value and truthful comparisons](../../Development%20Studies/Economy%20and%20progression/Bundle%20value%20and%20truthful%20comparisons.md).

## Evidence limits
Tier sizes k are invented; the direct price range is a starting proposal, not a computed optimum.

## Next exercise
Read real tier sizes from Shop192 (read-only), fill the table, and compute the expected number of packs to get *any* new hero at collection sizes 3, 15, 30 and 50.

Related: [Track L index](INDEX.md) · [35 Unlock pacing](35%20Hero%20unlock%20pacing%20and%20the%20free%20roster.md) · [51 Pack audit](51%20Character%20Pack%20paid%20random%20item%20audit.md) · [Economic scenarios before price changes](../../Development%20Studies/Economy%20and%20progression/Economic%20scenarios%20before%20price%20changes.md)
