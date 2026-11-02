---
title: "Target scoring with commitment and crowd pressure"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Target scoring with commitment and crowd pressure

## SMASH production guidance

Choosing the nearest enemy every decision creates twitchy target switching and repeated dogpiles. Score candidates using visible information, reachable distance, current engagement, recent threat and existing attacker pressure. Then add commitment hysteresis so a slightly better score does not immediately abandon a useful fight. A strong new threat can still justify switching.

Keep the score explainable. Separate terms and record the winning reason in diagnostic traces. Do not let a low-health bonus dominate so strongly that every bot ignores its own nearby opponent to chase the same vulnerable player. Personality can adjust priorities within bounded ranges while the shared eligibility rules remain identical.

A failure occurs when an invalid target remains highly scored because its remembered damage contribution never decays. Another is using Euclidean distance across a wall as if it were reachable distance, causing endless pursuit of a visually close but inaccessible opponent. Perception and navigation should supply uncertainty rather than fabricate precise knowledge.

Validate encounters with two equally near enemies, a hidden former attacker, a crowded target and a new threat interrupting pursuit. Inspect switch frequency, time spent traveling and distribution of attackers across targets. The desired result is active independent combat, consistent with the owner's bot preference, not a mathematically optimal team of omniscient opponents. No target-scoring weights were changed during this research.

Basis: Navigation routes can differ from straight-line distance. [Pathfinding](https://create.roblox.com/docs/characters/pathfinding). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Bot perception with honest last-known information](Bot%20perception%20with%20honest%20last-known%20information.md), [Tactical spacing around approved move ranges](Tactical%20spacing%20around%20approved%20move%20ranges.md), [Bot personalities as bounded decision policies](Bot%20personalities%20as%20bounded%20decision%20policies.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)
