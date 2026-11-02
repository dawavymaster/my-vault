---
title: "Sample size, confidence and when to act"
tags: [research, design, analytics, statistics]
date: 2026-10-25
status: research-complete-implementation-false
---
# Sample size, confidence and when to act

**Purpose.** Prevent balance and economy changes based on noise, by knowing roughly how much data a conclusion needs.

## Mechanism
Ian Schreiber (Game Balance Concepts Level 8) summarises the minimum toolkit:
- **Mean, median, standard deviation**. Comparing mean and median reveals skew (a few outliers pulling the average).
- **Outliers**: investigate them; they may be exploits.
- **Sample size**: small samples mislead; there is never 100% certainty, only confidence intervals.
- **Correlation is not causation** ([21](21%20Correlation%20traps%20in%20hero%20statistics.md)).
- Metrics measure proxies; you cannot measure fun directly.

Roblox Experiments documentation gives platform-specific rules: experiments run 14 to 60 days; a metric is significant when its confidence interval excludes 0%; the **minimum detectable effect (MDE)** tells you in advance whether an experiment can find anything; games under about 1,000 DAU may struggle to get useful results; novelty effects distort early days, so run the full duration.

## Application to Smash Universe
Rule-of-thumb arithmetic for FFA win rate (normal approximation, 95% interval roughly ±2 standard errors):
- A hero's true win rate p = 0.167 over n rounds has standard error sqrt(p(1-p)/n).
- n = 100 rounds: SE ≈ 0.037, interval ≈ 9% to 24%. Useless.
- n = 400: SE ≈ 0.019, interval ≈ 13% to 20%.
- n = 1,000: SE ≈ 0.012, interval ≈ 14% to 19%.
So telling a 22% hero from a 16.7% hero needs several hundred human rounds *per hero*, per band if split. With 60 heroes that is tens of thousands of rounds. Until then:
- use pooled, longer windows (two to four weeks);
- act on extreme outliers only (God and Garbage tier);
- combine data with tier polls and bot gauntlets;
- record every decision with the sample it used.

## Failure checklist
- [ ] A hero nerfed on a weekend's data.
- [ ] Averages reported without counts.
- [ ] Mean used where a few whales or exploiters skew it (use median too).
- [ ] An experiment launched on a game with too few DAU for its MDE.
- [ ] A patch shipped during a running experiment, polluting it.

## Sources
- Ian Schreiber, Game Balance Concepts Level 8, Metrics and Statistics: https://gamebalanceconcepts.wordpress.com/2010/08/25/level-8-metrics-and-statistics/. Statistics and metrics sections read.
- Roblox, Experiments (MDE, durations, significance, early harm, sample ratio mismatch): https://create.roblox.com/docs/production/experiments. Read in full.

## Evidence limits
The interval figures use a simple normal approximation that is rough for small n; a proper binomial interval is better once real data exists.

## Next exercise
Add a "rounds needed" column to the balance spreadsheet that computes the 95% half-width from each hero's round count, and greys out decisions when it is wider than 4 percentage points.

Related: [Track L index](INDEX.md) · [18 FFA metrics](18%20Win%20rate%20and%20pick%20rate%20analogues%20for%20FFA.md) · [44 Experiments](44%20Experiments%20and%20configs%20for%20safe%20tuning.md) · [Metric guardrails and tradeoffs](../../Development%20Studies/Analytics%20and%20live%20operations/Metric%20guardrails%20and%20tradeoffs.md)
