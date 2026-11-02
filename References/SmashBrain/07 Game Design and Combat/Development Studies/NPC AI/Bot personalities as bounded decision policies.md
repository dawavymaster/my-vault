---
title: "Bot personalities as bounded decision policies"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Bot personalities as bounded decision policies

## SMASH production guidance

Personality should change how a bot chooses among legal actions, not secretly grant different combat rules. Define a small set of interpretable tendencies: aggression, target commitment, preferred spacing, reaction variability and willingness to disengage. Keep cooldowns, move reach, damage and G-only control permissions in the shared combat policy.

Avoid independently randomizing every decision. A bot that alternates between extreme aggression and caution each tick has noise rather than character. Sample a coherent profile at an appropriate lifecycle boundary, then allow limited situational variation. Record the profile seed and version for investigations without exposing economy randomness or assuming complete physics replay.

A failure occurs when several parameters multiply into an unintended extreme, such as short reaction delay plus high parry probability plus relentless pressure. Another is a cautious bot that never commits and violates the owner's active-hunting preference. Evaluate combined behavior in encounters, not only each number's permitted range.

Validate representative personalities against the same opponent and arena scenario. Compare engagement time, target switching, attempted defenses, successful attacks and idle periods. Use several runs and inspect recordings because one numerical metric can reward dull behavior. The desired result is recognizable variation with fair mistakes, not difficulty achieved through hidden damage bonuses. Historical personality counts and percentages remain unverified until current source and runtime evidence are inspected.

Basis: Typed configuration can constrain personality parameter records. [Luau table types](https://luau.org/types/tables/). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Target scoring with commitment and crowd pressure](Target%20scoring%20with%20commitment%20and%20crowd%20pressure.md), [Tactical spacing around approved move ranges](Tactical%20spacing%20around%20approved%20move%20ranges.md), [Deterministic randomness for reproducible investigations](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Deterministic%20randomness%20for%20reproducible%20investigations.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)
