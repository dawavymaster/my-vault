---
title: "Balance patterns read from patch notes"
tags: [research, battlegrounds, genre, balance, patch-notes, deep-dive]
date: 2026-10-25
---
# Balance patterns read from patch notes

**Purpose.** Turn about 60 JJS and HBG patch lines into reusable balance rules: what the genre keeps having to fix. Read this before any SMASH balance pass.

## Patterns, with examples (official logs via wikis)
1. **Hitboxes go up, then down.** HBG: "larger hitbox" (v1.1), "M1 hitbox size increase" (v1.3), "Manchester hitbox increased" (v1.3), then "hitbox size reduced" (v3.6). JJS: "increased the hitbox size of Thin Ice Breaker", "removed all extended hurtboxes". Launch generous, tighten as players improve.
2. **Endlag is tuned separately for hit, miss and block.** JJS: "decreased Homerun's hit endlag", "decreased Elbow Drop's endlag on miss", "decreased Sky Distortion's endlag when hitting a blocking enemy".
3. **Strong moves get tells or restrictions, not just damage cuts.** JJS: a held beam "now warns the enemy before firing"; Blind Rage and Thin Ice Breaker "can no longer hit ragdolled players"; Pebble Throw "is no longer blockable from all sides". HBG: Delaware "will only ragdoll if they are close", Infinite 100 % usable once per ultimate.
4. **Ragdoll and stun durations change in tenths of seconds.** JJS: "decreased Speed Crash's ragdoll time by 0.25 s", "increased Cursed Buds ragdoll time by 0.15 s", Pebble Throw stun to 0.45 s. HBG: "every punch's stun is now longer".
5. **Cooldowns move in 1-6 s steps.** JJS V1.81 alone: +1 s, +2 s, -2.5 s, -3 s, -6 s on different moves.
6. **Armor is a frequent lever.** HBG gave and removed hyper armor on several moves.
7. **Escape rules get patched against loops.** JJS "Bud Shot no longer prevents evasive gain"; "Blind Rage no longer cancels ragdoll early"; getup infinites marked outdated.
8. **Ultimate pacing is retuned early.** HBG raised ultimate gain twice in the first month and changed Green Hero's ultimate duration by +50 %.
9. **Fun features become standard.** HBG made all cooldowns reset on a kill (v2.3); JJS made beam clashes 10 s and equal-weight.
10. **Bugs often involve physics.** JJS: "fixed certain melee attacks flinging you if shift locked", "made it harder to fall through floors when ragdolled"; TSB: "fixed Earth Splitting Strike fling bug".

## Application to Smash Universe
- Tune in the genre's step sizes: stun and control in 0.05-0.25 s steps (inside the owner's caps), cooldowns in 1-3 s steps, damage in about 10 % steps.
- Prefer adding a tell or restriction over cutting damage when a move feels unfair (pattern 3); SMASH's taste for spectacle survives that way.
- Keep a "balance changelog" table in each hero note with date, old value, new value and reason.
- The owner's own changes follow the same shape (cooldowns +20 %, M1 hitstun 0.43 → 0.3, parry stun 0.55 → 0.35, ability damage x0.9), so these patterns match SMASH's existing practice.

## Failure checklist
- [ ] A balance change is made without recording the old value.
- [ ] A move is nerfed in damage when the real problem was a missing tell.
- [ ] Several properties change at once, so nobody knows which mattered.
- [ ] Physics fling bugs are treated as balance problems.

## Sources
- JJS Update Log V1.81-V1.83: https://jujutsu-shenanigans.fandom.com/wiki/Update_Log/V1.90_to_V1.81
- HBG Update Log (2023): https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- TSB KJ update notes: https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes
- SMASH: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (2026-10-12, 2026-10-17 balance decisions), [Game overview](../../SMASH%20Systems/INDEX.md) (10 % ability damage)

## Evidence limits
Patch notes describe changes, not the data behind them. The sample is JJS's latest three versions and HBG's first two months.

## Next exercise
Add a "balance changelog" section template to one hero note (Spider-Man) with the X move exception history filled in, as a model for the rest.

Related: [Track G index](INDEX.md) · [25 Endlag](25%20Endlag%20and%20whiff%20punishment.md) · [26 Armor taxonomy](26%20Armor%20invulnerability%20and%20i-frame%20taxonomy.md) · [65 Tuning sheet](65%20Proposed%20tuning%20sheet%20to%20test.md)
