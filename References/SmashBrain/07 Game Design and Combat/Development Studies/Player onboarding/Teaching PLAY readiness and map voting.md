---
title: "Teaching PLAY readiness and map voting"
tags: [development, product, player-onboarding ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Teaching PLAY readiness and map voting

PLAY can mean immediate entry in one game and readiness for a timed cycle in another. SMASH's owner notes specify that PLAY marks the player ready while rounds and voting advance automatically. Onboarding must teach that relationship without implying that clicking faster starts the match sooner.

A proposed explanation should connect current phase, player status and next event in one place. For example, readiness can remain visible while the vote becomes available. The exact wording and placement should use the approved UI, and current phase durations must be inspected before they are quoted as live facts.

Failure cases include a newcomer repeatedly pressing PLAY because nothing appears to happen, voting while assuming they are automatically enrolled, or believing that a map image is a teleport button. A tutorial that advances only after a timer can also misread normal waiting as player failure.

Validate the sequence at different join moments: early waiting, mid-vote and during an active round. Ask players to explain when they will enter and whether they are committed. Include a canceled readiness choice and a delayed map load. The outcome should be a concise phase explanation that updates with actual state, rather than a long tutorial describing a sequence the player may have joined halfway through.

Research basis: [Roblox — Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques) — contextual instruction and timed hints are onboarding techniques; [Roblox — Input Action System](https://create.roblox.com/docs/input/input-action-system) — input contexts can be prioritized, enabled and disabled. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Match flow](../../SMASH%20Systems/Match%20flow.md) — historical automatic-cycle description and newer dated correction.

Related: [Player onboarding index](INDEX.md), [The first actionable moment](The%20first%20actionable%20moment.md), [Joining friends without losing orientation](Joining%20friends%20without%20losing%20orientation.md), [First-session goals and a clean stopping point](First-session%20goals%20and%20a%20clean%20stopping%20point.md)
