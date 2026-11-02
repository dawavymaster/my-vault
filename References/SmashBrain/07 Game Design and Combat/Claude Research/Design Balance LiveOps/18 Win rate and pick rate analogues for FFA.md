---
title: "Win rate and pick rate analogues for FFA"
tags: [research, design, balance, analytics, data]
date: 2026-10-25
status: research-complete-implementation-false
---
# Win rate and pick rate analogues for FFA

**Purpose.** Translate the win-rate and pick-rate frameworks that MOBA and hero-shooter studios publish into numbers that make sense for SMASH's six-player FFA with bots.

## Mechanism
Riot's published frameworks:
- **Wild Rift**: a champion is probably overpowered if it performs too well in *any* skill band, and probably underpowered if it underperforms in *all* bands. Above 56% win rate across the board triggers consideration of an emergency hotfix. Pick rate filters out off-role picks. The numbers are guidelines; high-skill-cap champions may sit below 50% on purpose because they dominate in expert hands. Worked examples in the post: a champion at 56% in average play but under 50% in skilled play would likely be nerfed for average players; one at 47% everywhere with low pick rate would likely not be buffed if it is a mastery champion.
- **League (PC), Elite band**: overpowered if ban rate exceeds 50%, or win rate exceeds 54% with below-average bans (52.5% if bans exceed 5x average); underpowered if combined pick and ban rate is under 7.5%. Elite thresholds are set 0.5% above Skilled ones because top players beat weaker opponents more often.
- **Overwatch**: win rate is never the only input; pick rate, skill tier, region, platform and frustration also count.

## Application to Smash Universe
In 1v1 games win rate centres on 50%. In six-player FFA a random hero "wins" about 1 in 6 rounds (16.7%). Use these metrics per hero, from human players only:

| Metric | Neutral expectation | Watch line (proposal) |
| --- | --- | --- |
| Round win rate | ~16.7% with 6 fighters | above ~22% or below ~12% |
| Average placement (1-6) | 3.5 | outside 3.0-4.0 |
| KO share (KOs / all KOs in rounds played) | ~1/6 | above 0.22 |
| Deaths per minute | roster median | far above median = fragile |
| Pick rate (of human picks, among heroes owned) | depends on ownership | top 3 above 15% each |

Key adjustments:
- **Ownership**: heroes are pack-locked, so pick rate must be measured among players who *own* the hero, or rare heroes look unpopular.
- **Bots**: exclude bot outcomes from hero ratings, but record them separately as a kit-strength signal.
- **Lobby size**: normalise by the number of fighters in the round, since late joins and bot departures vary it.
- **Ban rate** has no SMASH equivalent; the post-round "felt unfair" vote ([10](10%20Perceived%20power%20versus%20measured%20power.md)) is the closest frustration signal.

## Failure checklist
- [ ] 50% used as the target in FFA.
- [ ] Bots counted in hero win rates.
- [ ] Pick rate of a Mythical hero compared with a free Common without ownership correction.
- [ ] Action taken on a metric from a few dozen rounds ([20](20%20Sample%20size%20confidence%20and%20when%20to%20act.md)).
- [ ] One skill band (new players) drives every decision ([19](19%20Skill%20bands%20before%20win%20rates.md)).

## Sources
- Riot, Wild Rift "Dev: balance framework update": https://wildrift.leagueoflegends.com/en-us/news/dev/dev-balance-framework-update/ (text read through summary; threshold tables are images and were not visible).
- Riot, "Quick Gameplay Thoughts: March 20" (Elite band criteria): https://www.leagueoflegends.com/en-us/news/dev/quick-gameplay-thoughts-march-20/ (summary).
- Overwatch Director's Take: https://overwatch.blizzard.com/en-us/news/24107495 (summary).
- Local: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Balance telemetry without false causality](../../Development%20Studies/Analytics%20and%20live%20operations/Balance%20telemetry%20without%20false%20causality.md).

## Evidence limits
Riot's numbers are for 5v5 team games with different variance; the SMASH watch lines are proposals, not validated thresholds. Riot thresholds are dated and change.

## Next exercise
Compute what 16.7% win rate means in rounds: how many rounds per hero are needed before 22% is distinguishable from 16.7% (see [20](20%20Sample%20size%20confidence%20and%20when%20to%20act.md)).

Related: [Track L index](INDEX.md) · [22 Telemetry](22%20Balance%20telemetry%20with%20AnalyticsService.md) · [27 Spreadsheet](27%20Balance%20spreadsheet%20template.md) · [21 Correlation traps](21%20Correlation%20traps%20in%20hero%20statistics.md)
