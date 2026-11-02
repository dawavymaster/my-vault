---
title: "Experiments and configs for safe tuning"
tags: [research, roblox, analytics, experiments, liveops]
date: 2026-10-25
status: research-complete-implementation-false
---
# Experiments and configs for safe tuning

**Purpose.** Use Roblox's built-in Configs and Experiments to change numbers without full republishes, and to test changes causally when the player count allows.

## Mechanism
From Roblox's Experiments page (and Configs as referenced across the design docs):
- **Configs** hold values the game reads at runtime (`ConfigService:GetConfigAsync()`), changeable from Creator Hub without restarting servers. They can be conditional on player attributes.
- **In-game experiments** test config values: up to two variants plus control; a rollout percentage; optional audience targeting (country, tenure, spender tier). Duration 14-60 days. Players are enrolled the first time `GetValue` is called on a player snapshot from `GetConfigForPlayerAsync(player)`, so call it only when the player reaches the feature. Enrolment is per session for targeted experiments; persist yourself if continuity matters.
- The config key is **locked** while an experiment runs.
- **Metrics tracked**: D1, D7, playtime, ARPU, ARPPU, payer conversion, session time. Early harm checks every 5 minutes in the first 24 h for playtime (-10%), ARPU (-20%) and payer conversion (-20%), but only once a comparison has 10,000+ players. **Sample ratio mismatch** alerts mean results are invalid.
- Significance = confidence interval excludes 0%. Check **MDE** first; games under about 1,000 DAU may struggle. Run full duration (novelty effect). Avoid other changes during experiments. Document hypotheses and decisions.
- **Matchmaking experiments**: one at a time, 100% rollout recommended.

## Application to Smash Universe
Config candidates (no experiment needed, just live tuning): ability cooldown multipliers, bot skill steps, Credits rewards per action, hint timings, daily quest targets, event start/end flags. This matches the earlier proposal to keep balance minors off full republishes ([25](25%20Patch%20cadence%20hotfix%20minor%20and%20major.md)).

Experiment candidates once DAU allows:
- Starting Credits 900 vs 1,750 (first pack in session one) on D1/D7.
- Parry hint at 10 vs 20 blocked hits on D1.
- Bot share for new players on D1.
Avoid experimenting on combat balance between players in the same server (two players with different cooldowns in one fight is unfair); experiment on onboarding, bots and economy instead.

## Failure checklist
- [ ] `GetConfigForPlayerAsync` called on join for a feature most never reach (dilutes the sample).
- [ ] Experiment run with an MDE over 100%.
- [ ] A content update shipped mid-experiment.
- [ ] Player-versus-player combat values differing inside one server.
- [ ] Decisions taken from early-harm readings.

## Sources
- Roblox, Experiments: https://create.roblox.com/docs/production/experiments. Read in full.
- Roblox, Release game updates (configs to ship content early and switch it on): https://create.roblox.com/docs/projects/update-games. Read in full.
- Roblox Onboarding and Onboarding techniques (Configs and Experiments for tuning thresholds): https://create.roblox.com/docs/production/game-design/onboarding and https://create.roblox.com/docs/production/game-design/onboarding-techniques.
- Not read: the dedicated Configs page (https://create.roblox.com/docs/production/configs); details above come from references in other pages.
- Local: [Experiment hypotheses and guardrails](../../Development%20Studies/Analytics%20and%20live%20operations/Experiment%20hypotheses%20and%20guardrails.md).

## Evidence limits
The Configs page itself was not read; quotas and limits for config keys are unknown. SMASH DAU (and so feasibility) is unknown.

## Next exercise
Read the Configs page and list which SMASH tunables are hard-coded constants today that could move to configs, ranked by how often the owner asks to change them.

Related: [Track L index](INDEX.md) · [20 Sample size](20%20Sample%20size%20confidence%20and%20when%20to%20act.md) · [65 Release timing](65%20Server%20restarts%20and%20release%20timing.md) · [59 Pricing tests](59%20Managed%20and%20regional%20pricing%20and%20price%20tests.md)
