---
title: "Correlation traps in hero statistics"
tags: [research, design, analytics, statistics, balance]
date: 2026-10-25
status: research-complete-implementation-false
---
# Correlation traps in hero statistics

**Purpose.** List the specific ways SMASH hero numbers can point at the wrong cause, so nobody nerfs a hero for something its players, not its kit, explain.

## Mechanism
Schreiber's Puerto Rico example: 95 of 100 winners bought the Factory. That might mean the Factory is too strong, or that leading players tend to buy it, or that an earlier purchase causes both, or that the sample is too small and the pattern is chance. Statistics shows *that* two things move together, never *why*. The fix is to list every explanation, then collect data that tells them apart.

## Application to Smash Universe
Confounders specific to SMASH:
1. **Rarity and ownership.** Mythical and Legendary heroes come from packs. Their owners are likely veterans or spenders, who play more and better. A Mythical hero's high win rate may be its owners' skill. Compare the *same players* on different heroes, or use skill bands ([19](19%20Skill%20bands%20before%20win%20rates.md)).
2. **Free Commons.** Spider-Man, Batman and Green Arrow are what brand-new players use; their numbers include every first-round player. Low results may be newcomers, not weak kits.
3. **Bot lobbies.** Rounds with five bots measure "hero versus bots". Bot difficulty and personality mix vary by roll, so a hero picked more in quiet servers looks stronger.
4. **Late joins.** A player entering mid-round with zero KOs drags down their hero's numbers.
5. **Map.** Two released maps (Metropolis, Kahndaq/Sunfall) may favour different ranges.
6. **Patch boundaries.** Data spanning a patch mixes two versions of the hero; annotate releases ([Release annotations](../../Development%20Studies/Analytics%20and%20live%20operations/Release%20annotations%20and%20observation%20windows.md)).
7. **Staff accounts.** The owner and staff own everything and may test heroes; exclude staff UserIds.
8. **Leaderboard grinders.** A few players with huge round counts dominate one hero's sample; cap per-player contribution.

## Failure checklist
- [ ] Hero results reported without the share of bot rounds.
- [ ] Rarity tier and win rate compared without controlling for player skill.
- [ ] Data window crosses a patch with no split.
- [ ] Staff rounds included.
- [ ] One player provides more than 20% of a hero's rounds.

## Sources
- Ian Schreiber, Game Balance Concepts Level 8 (correlation and causality, outliers, population samples): https://gamebalanceconcepts.wordpress.com/2010/08/25/level-8-metrics-and-statistics/. Read.
- Local: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Public release](../../SMASH%20Systems/Public%20release.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Balance telemetry without false causality](../../Development%20Studies/Analytics%20and%20live%20operations/Balance%20telemetry%20without%20false%20causality.md).

## Evidence limits
The confounders are reasoned from SMASH's systems, not observed in data.

## Next exercise
For each confounder, name the one field the telemetry must carry to control for it (for example, `botsInRound`, `joinedLate`, `isStaff`, `patchVersion`).

Related: [Track L index](INDEX.md) · [20 Sample size](20%20Sample%20size%20confidence%20and%20when%20to%20act.md) · [22 Telemetry](22%20Balance%20telemetry%20with%20AnalyticsService.md) · [29 Rarity](29%20Rarity%20is%20a%20collection%20tier%20not%20a%20power%20tier.md)
