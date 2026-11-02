---
title: "Training dummies and practice tools"
tags: [research, battlegrounds, genre, training, dummies, practice, deep-dive]
date: 2026-10-25
---
# Training dummies and practice tools

**Purpose.** Describe the genre's practice tools, which replace formal tutorials for most players, and compare with SMASH's Training Grounds. Read this before building practice features.

## Mechanism, in my words
- **A public dummy in the main map:** JJS has a dummy outside the café with 100 HP and 0 ping that shows a green square turning red when stunned or ragdolled, and walks back to its spot after a minute. HBG's Weakest Dummy (110 HP) sits in the middle of the map, fills the ultimate bar at half rate and is where people "learn new combos"; seasonal dummies appear in events.
- **Private-server dummy menu:** JJS private servers can spawn a low-HP dummy (test finishers and kill sounds), an immortal dummy (test combos), an attacking dummy (test burst and counters), a blocking dummy, a bullet dummy (test projectile counters), a counter dummy, and an evasive dummy that always ragdoll-cancels when it can. HBG's private-server pass spawns a punching dummy that does full M1 chains (find uninterruptible combos).
- **Practice commands as a product:** HBG's 499-Robux pass includes game speed, give ultimate, no cooldowns, gravity and hitbox multiplier; TSB sells "Private Servers+" for 499.
- **Learning by watching:** the genre's wikis are full of combo strings written by players; HBG's combo page is a community-built practice list.

## Application to Smash Universe
SMASH has a full [Tutorial](../../SMASH%20Systems/Tutorial.md) in the Training Grounds (punch, moves, combo, parry, dash, ultimate) with an always-blocking visitor that refills below 40 HP, and [Training AI](../../SMASH%20Systems/Training%20AI.md).
- **Proposals:** (1) a **behaviour dummy panel** in the Training Grounds modelled on JJS: idle, blocking, attacking (M1 strings), parrying, low-HP and immortal dummies, each labelled with what it teaches; (2) a stun indicator above training dummies (green/red) so players see whether their string is "true"; (3) a combo display while training (damage total, hits in stun).
- Keep training separate from match rewards (the tutorial already blocks quests, score and ultimate charge).

## Failure checklist
- [ ] Players can farm ultimate charge or quest progress on dummies.
- [ ] Dummies behave unlike real players (blocking from all sides, 0 reaction time) and teach wrong habits.
- [ ] The only way to practise a combo is in a live match.
- [ ] Practice tools require a purchase.

## Sources
- JJS Dummy (variants and indicator): https://jujutsu-shenanigans.fandom.com/wiki/Dummy
- HBG Weakest Dummy and Gamepasses (private server commands): https://heroes-battlegrounds.fandom.com/wiki/Weakest_Dummy , https://heroes-battlegrounds.fandom.com/wiki/Gamepasses ; update log v1.6: https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- TSB game-pass list (platform data): see [09](09%20Matrix%20-%20monetisation.md)
- SMASH: [Tutorial](../../SMASH%20Systems/Tutorial.md), [Training AI](../../SMASH%20Systems/Training%20AI.md)

## Evidence limits
Feature lists from wikis; no observation of how players use dummies.

## Next exercise
Specify the six SMASH training dummies in one table (behaviour, HP, what it teaches, which existing bot code it reuses) and hand it to the Training AI note's owner.

Related: [Track G index](INDEX.md) · [47 Onboarding](47%20Genre%20onboarding%20and%20the%20kill-badge%20funnel.md) · [40 Damage counters](40%20Damage%20counters%20and%20confirmation%20feedback.md) · [53 Custom servers](53%20Custom%20servers%20and%20user-made%20movesets.md)
