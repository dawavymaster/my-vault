---
title: "Character kit design patterns"
tags: [research, battlegrounds, genre, kits, character-design, roster, deep-dive]
date: 2026-10-25
---
# Character kit design patterns

**Purpose.** Extract how genre kits are built (four moves, a special, an awakened set), so SMASH's X/C/V/G kits can be checked against a known structure. Read this when designing or reworking any hero kit.

## Structure, in my words
- **TSB:** four moves with 10-20 s cooldowns and damage stated as % of health (Strongest Hero: Normal Punch 30 %, 20 s; Consecutive Punches 15 %, 15 s, can hit ragdolled players; Shove 7 %, 10 s, reflects projectiles, unblockable; Uppercut 15 %, 20 s, unblockable launcher). A passive (2x ultimate charge; kill heals for Hero Hunter). The ultimate swaps the kit.
- **JJS:** four moves on 1-4, a special on R (utility: cancel, mobility, empower), a passive, cosmetics, and an awakened kit with four more moves and a new special. Cooldowns 14-20 s (Vessel). HP varies (Vessel 85).
- **HBG:** characters described by playstyle: Green Hero is aggressive with moves that become unblockable when done right and two hyper-armor moves; Mastered Green Hero has huge combos, invulnerability on impact and very long cooldowns.

## Recurring move roles across kits
| Role | What it does | Examples |
|---|---|---|
| Opener / approach | Closes distance, starts a combo | JJS Cursed Strikes (slide then flurry), HBG front-dash punch |
| Extender | Keeps the target in stun or ragdoll | TSB Consecutive Punches (hits ragdolled targets) |
| Launcher | Sends the target up for follow-ups | TSB Uppercut |
| Grab / command throw | Beats block | JJS Crushing Blow (unblockable grab), Hero Hunter Lethal Whirlwind Stream |
| Counter | Punishes attacks | JJS Manji Kick, TSB Prey's Peril |
| Projectile / zoning | Controls space | JJS Reserve Balls, Piercing Blood |
| Utility / special | Changes rules (cancel, mobility, empower) | JJS Combat Instincts, Boogie Woogie |

Most kits mix four of these roles. TSB calls Strongest Hero "a good starter character" because three of its moves extend combos easily, and Hero Hunter "one of the easiest to combo with". Easy-to-combo starters are deliberate.

## Application to Smash Universe
SMASH heroes have X/C/V plus G, a Q dash in the hero's style (no damage), and cards colour-coded by type.
- **Proposal:** label every X/C/V with one role from the table, and check each hero covers at least an approach and either a grab or an unblockable (to beat block). Heroes with three projectiles and no close tool will struggle in neutral.
- Make the three Common heroes the "starter characters": easy bread-and-butter combos, clear tools.
- Hold-and-release (green card) abilities are SMASH's equivalent of JJS HOLD variants; keep their charge visible.
- Grab abilities obey the 0.35 s freeze cap (Spider-Man X is the named exception).

## Failure checklist
- [ ] A hero has no way to beat a blocking opponent.
- [ ] A hero has no way to start an exchange beyond M1.
- [ ] Two heroes have functionally identical kits (the genre punishes clones).
- [ ] A starter hero's combo needs advanced timing.

## Sources
- TSB fan wiki: https://the-strongest-battlegrounds.fandom.com/wiki/The_Strongest_Hero , https://the-strongest-battlegrounds.fandom.com/wiki/Hero_Hunter
- JJS Characters and Vessel: https://jujutsu-shenanigans.fandom.com/wiki/Characters , https://jujutsu-shenanigans.fandom.com/wiki/Vessel
- HBG Playstyles and Tier List: https://heroes-battlegrounds.fandom.com/wiki/Playstyles , https://heroes-battlegrounds.fandom.com/wiki/Tier_List
- SMASH: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (cards, grab cap), [Q dash](../../SMASH%20Systems/Q%20dash.md), [Track I character combat identity](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)

## Evidence limits
Kit data from wikis; role labels are my classification.

## Next exercise
Fill the role table for the three Common heroes from their current ability configs and mark any missing role.

Related: [Track G index](INDEX.md) · [14 Neutral](14%20M1%20trading%20and%20the%20neutral%20game.md) · [17 Attack tags](17%20Counter%20moves%20and%20attack-type%20tables.md) · [64 Slot mapping](64%20Mapping%20genre%20slots%20to%20X%20C%20V%20G%20and%20Q.md)
