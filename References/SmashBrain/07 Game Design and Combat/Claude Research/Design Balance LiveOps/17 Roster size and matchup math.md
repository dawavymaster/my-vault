---
title: "Roster size and matchup math"
tags: [research, design, roster, testing]
date: 2026-10-25
status: research-complete-implementation-false
---
# Roster size and matchup math

**Purpose.** Show how fast balance work grows with roster size, and what that means for how SMASH releases and tests heroes.

## Mechanism
The number of distinct pairings in a roster of n characters is n(n-1)/2 (excluding mirrors). Sirlin uses this to warn that 20 characters means 190 matchups and 100 characters means 4,950: about 26 times the pairs, and in practice far harder than that because interactions compound. He calls very large rosters and heavy customisation a "shaky foundation" for balance.

Worked numbers:

| Heroes | Pairs | FFA note |
| --- | --- | --- |
| 20 | 190 | testable by a small team |
| 60 (public) | 1,770 | not testable pair by pair |
| 140 (full) | 9,730 | impossible to test exhaustively |

For six-player FFA the number of distinct lobbies is enormous (combinations of 6 from 60 is about 50 million), which is why FFA balance must rely on aggregate statistics, not lobby-by-lobby testing.

## Application to Smash Universe
- The owner already holds back most of the roster ([Public release](../../SMASH%20Systems/Public%20release.md)): 60 public, the rest saved for updates. That is the right call for balance as well as content cadence.
- **Release in slices**: add 2-4 heroes per update so each slice can be tested against the current top tier.
- **Test against the top tier, not everyone**: a new hero's important matchups are against the five most-picked heroes, plus its own family.
- **Global failsafes over pair fixes** ([05](05%20Self-balancing%20failsafes%20in%20the%20combat%20system.md)): only rules that apply to every hero scale to 1,770 pairs.
- **Bot-only rounds** let the server play many lobbies cheaply to catch extreme outliers before players see them.
- Customisation (skins) must stay cosmetic; any stat-changing customisation multiplies the space further.

## Failure checklist
- [ ] Ten heroes released at once with no test slice.
- [ ] A hero is "balanced" after testing in duels only.
- [ ] Skins or perks that change stats.
- [ ] Balance meetings discuss individual pairs instead of top-tier and family checks.
- [ ] No automated way to run many test lobbies.

## Sources
- Sirlin, Part 3: Fairness (a shaky foundation: too many characters, too much customisation): https://www.sirlin.net/articles/balancing-multiplayer-games-part-3-fairness. Read in full.
- Local: [Public release](../../SMASH%20Systems/Public%20release.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Roster slices for useful playtests](../../Development%20Studies/Game%20design/Roster%20slices%20for%20useful%20playtests.md).

## Evidence limits
The pair counts are arithmetic. How much FFA dilutes matchup effects has not been measured for SMASH.

## Next exercise
Write a bot-only "gauntlet" spec: each candidate hero plays N bot rounds against the current top five picks, logging placement and KO share.

Related: [Track L index](INDEX.md) · [16 Design space](16%20Exploring%20design%20space%20across%20many%20kits.md) · [20 Sample size](20%20Sample%20size%20confidence%20and%20when%20to%20act.md) · [12 Counter-matchups](12%20Counter-matchups%20without%20special-case%20fixes.md)
