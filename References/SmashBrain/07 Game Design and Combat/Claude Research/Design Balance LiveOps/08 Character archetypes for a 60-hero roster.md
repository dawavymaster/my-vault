---
title: "Character archetypes for a 60-hero roster"
tags: [research, design, roster, archetype]
date: 2026-10-25
status: research-complete-implementation-false
---
# Character archetypes for a 60-hero roster

**Purpose.** Give the roster a small set of play-style families so new heroes fill gaps instead of cloning old ones, and so balance can be checked per family.

## Mechanism
Fighting games group characters by game plan (Infil glossary):
- **Zoner**: wins from range with projectiles or long pokes and backs away.
- **Rushdown**: closes distance and keeps attacking with fast, tricky approaches.
- **Grappler**: slow, weak at range, devastating up close with throws.
- **All-rounder / shoto**: solid tools everywhere, few extremes.
- Plus mechanics-based types: **stance** characters (moves change by stance), **install** characters (a timed powered-up state), **puppet** or summon characters (control two bodies).

Sakurai's Brawl GDC talk (reported by Game Developer) stresses that individuality was the main roster-selection factor, ahead of balance and cost, and that hidden parameters (speed, weight, hit-back strength, attack power) are where much of a character's identity and balance actually live.

## Application to Smash Universe
Map SMASH's existing language onto families instead of inventing new labels:
- Card colours already describe ability shape: **blue ranged, red close, green hold-and-release** ([Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)). A hero's colour mix is a first archetype signal: mostly blue = zoner, mostly red = rushdown/grappler, green-heavy = charge character.
- Movement tiers and fliers ([Movement and speed tiers](../../SMASH%20Systems/Movement%20and%20speed%20tiers.md)): speedsters (Flash, A-Train, Reverse-Flash), fliers (kept unchanged by owner rule), grapplers in the movement sense (Spider-Man, Batman grapple instead of dash).
- Weight class (Track A [33](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/33%20Character%20weight%20classes%20as%20timing%20multipliers.md)): heavies trade speed for damage and durability.

Suggested SMASH families: **Brawler** (red, mid speed), **Blaster** (blue), **Grappler** (grab-heavy red), **Speedster** (fast, low damage, trails), **Flier** (vertical control), **Summoner/Construct** (Green Lantern style), **Charger** (green hold).

Use families to:
- check each family has a Common free option (currently Spider-Man, Batman, Green Arrow: grapple brawler, grapple brawler, ranged blaster);
- balance inside a family first, then across families;
- plan release slices so a patch does not add three Blasters at once.

## Failure checklist
- [ ] Two heroes in the same family have near-identical kits (chaff).
- [ ] A family has no free or cheap entry hero.
- [ ] Family labels are invented but never used in balance reviews.
- [ ] Identity lives only in VFX, while hidden stats are identical.
- [ ] A new hero's family is chosen after it is built.

## Sources
- Infil glossary entries Archetype, Zoner, Rushdown, Grappler, Shoto, Stance, Install: https://glossary.infil.net/
- Game Developer, "Best of GDC: Developing Super Smash Bros. Brawl": https://www.gamedeveloper.com/game-platforms/best-of-gdc-developing-i-super-smash-bros-brawl-i- (read via summary).
- Local: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Movement and speed tiers](../../SMASH%20Systems/Movement%20and%20speed%20tiers.md), [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md).

## Evidence limits
The family list is a proposal; the 60 released heroes have not been classified in this session.

## Next exercise
Classify the 60 released heroes into the seven families in a single table and count each family. Any family above 15 or below 4 is a roster-planning issue.

Related: [Track L index](INDEX.md) · [16 Design space](16%20Exploring%20design%20space%20across%20many%20kits.md) · [17 Roster math](17%20Roster%20size%20and%20matchup%20math.md) · [Protect character identity](../../Studio%20Mastery/Player%20Experience%20and%20Production/03%20Protect%20character%20identity%20with%20a%20small%20set%20of%20playable%20promises.md)
