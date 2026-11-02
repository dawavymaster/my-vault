---
title: "Tactical spacing around approved move ranges"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Tactical spacing around approved move ranges

## SMASH production guidance

An active bot should move with a reason, not constantly orbit at an arbitrary radius. Describe preferred spacing by the currently available attack family, opponent threat and room to retreat. A ranged hero may seek a clear line while a melee hero closes safely; both still use the same approved move definitions and cooldown rules as players.

Score a small set of candidate positions for reach, visibility, collision safety and crowd pressure. Avoid evaluating every point in a large grid each decision. Maintain commitment long enough to produce readable movement, then reconsider when the target or arena context changes. Keep an escape route in mind near edges instead of backing directly into a barrier.

A failure occurs when a bot's preferred range lies just outside its actual attack reach, so it endlessly circles without committing. Another is a retreat policy that always moves away from the target and leaves the playable floor. The movement decision must consider usable space and the attack it intends to enable.

Validate one melee matchup, one ranged matchup, an opponent guarding and a fight near cover or the arena edge. Measure time in effective range, attack opportunities and unsafe movement attempts. The goal is varied, active fights with counterplay, not perfect positioning. Any hero example is scoped to the current approved move definition rather than a proposed new ability.

Basis: Filtered spatial queries can evaluate candidate positions. [Raycasting](https://create.roblox.com/docs/workspace/raycasting). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Target scoring with commitment and crowd pressure](Target%20scoring%20with%20commitment%20and%20crowd%20pressure.md), [Direct steering without fighting authored movement](Direct%20steering%20without%20fighting%20authored%20movement.md), [Navigation costs and hazard semantics](Navigation%20costs%20and%20hazard%20semantics.md), [Arena combat and counterplay](../../../14%20Studio%20Production/Knowledge/Topics/Arena%20combat%20and%20counterplay.md)
