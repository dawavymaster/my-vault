---
title: "Skill bands before win rates"
tags: [research, design, balance, analytics, skill]
date: 2026-10-25
status: research-complete-implementation-false
---
# Skill bands before win rates

**Purpose.** Stop one population (new players, or the owner's friends) from deciding balance for everyone, by splitting hero results by player skill first.

## Mechanism
Riot evaluates champions in several MMR bands (named Regular/Average, Skilled, Elite, Pro in different posts). A champion that dominates any band is a problem for that band, while a champion weak in every band needs help. Elite thresholds are set slightly higher because the best players beat weaker opponents regardless of champion. Wild Rift's examples show why: one champion was strong only with average players and weak with skilled ones (a "stomps beginners" hero, nerfed carefully for low skill), while a high-skill-cap champion could stay under 50% because it is dangerous in expert hands.

Overwatch also splits by skill tier, region and platform.

## Application to Smash Universe
SMASH has no visible rank yet, so build bands from data the server already has:
- **Tenure band**: days since first play (0-1, 2-7, 8-30, 31+). Cheap and robust.
- **Experience band**: total rounds played (0-20, 21-100, 101-500, 500+).
- **Hidden skill rating** later ([23](23%20Hidden%20skill%20rating%20with%20Elo%20and%20Glicko-2.md)).

Read every hero metric per band. Typical patterns:
- *Strong only in the new band*: easy, oppressive early (big obvious hitboxes, long stuns). Fix readability or reduce low-skill payoff, not raw power.
- *Strong only in the veteran band*: high skill ceiling. Usually fine unless it becomes God tier there.
- *Weak in all bands*: buff.
- *Strong in all bands*: nerf.
Platform (mobile vs PC) is a second split worth checking for ranged heroes ([15](15%20Execution%20accessibility%20and%20one-button%20specials.md)).

Remember most early SMASH players will be in the new band; a raw roster-wide number mostly reflects them.

## Failure checklist
- [ ] Balance changes based on pooled data dominated by first-day players.
- [ ] Staff testing (all veterans) used as the only signal.
- [ ] A hero that farms new players is ignored because veterans beat it.
- [ ] Bands too small to read (combine bands before reading noise).
- [ ] Bands built from purchase data (spending is not skill).

## Sources
- Riot Wild Rift balance framework: https://wildrift.leagueoflegends.com/en-us/news/dev/dev-balance-framework-update/ (summary).
- Riot Quick Gameplay Thoughts March 20 (Elite band and the 0.5% offset): https://www.leagueoflegends.com/en-us/news/dev/quick-gameplay-thoughts-march-20/ (summary).
- Overwatch Director's Take (skill tier, platform): https://overwatch.blizzard.com/en-us/news/24107495.
- Roblox, Retention analytics (cohorts by first play date): https://create.roblox.com/docs/production/analytics/retention. Read in full.

## Evidence limits
The band cut points are proposals. Whether SMASH has enough players per band to read results is unknown.

## Next exercise
Decide which existing profile field holds total rounds played (or add one in a future authorised change) so bands can be derived server-side.

Related: [Track L index](INDEX.md) · [18 FFA metrics](18%20Win%20rate%20and%20pick%20rate%20analogues%20for%20FFA.md) · [23 Hidden rating](23%20Hidden%20skill%20rating%20with%20Elo%20and%20Glicko-2.md) · [Cohort interpretation and retention windows](../../Development%20Studies/Analytics%20and%20live%20operations/Cohort%20interpretation%20and%20retention%20windows.md)
