---
title: "Skill depth without control denial"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Skill depth without control denial

SMASH's G-only stun and knockdown rule is a productive design boundary. It asks ordinary combat to generate depth through spacing, timing, commitment, resource awareness and opponent prediction. A regular attack can matter because it reaches a useful position or creates a readable choice; it does not need to disable the defender's controls to feel consequential.

For each proposed regular-move adjustment, write the defender's options before, during and after the action. Distinguish a visual reaction from a gameplay lock. Preserve the approved locomotion and avoid importing a traditional fighting game's combo assumptions simply because the hero performs a similar animation.

Failure occurs when several harmless-looking penalties combine into effective immobilization. Short slows can overlap, repeated attack recovery can be forced, or camera disruption can make remaining controls unusable. Another failure is removing all commitment from attacks so defensive choices no longer matter.

Investigate an exchange from both sides with available actions listed at each event. Repeat against multiple attackers because free-for-all pressure changes the meaning of a small penalty. Ask whether a defender can identify and execute a viable response after a mistake. If the answer depends on a purchased hero or an undocumented input trick, the design needs more than numerical tuning. Any resulting change remains a proposal requiring explicit implementation scope.

Research basis: [Riot — Quick Gameplay Thoughts, September 1, 2022](https://www.leagueoflegends.com/en-us/news/dev/quick-gameplay-thoughts-9-1/) — exciting player moments can conflict with opponent counterplay. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Game design index](INDEX.md), [The repeatable fight decision loop](The%20repeatable%20fight%20decision%20loop.md), [Novelty versus learned combat language](Novelty%20versus%20learned%20combat%20language.md), [Roster slices for useful playtests](Roster%20slices%20for%20useful%20playtests.md)
