---
title: "An arena AI regression matrix across maps and lifecycles"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# An arena AI regression matrix across maps and lifecycles

## SMASH production guidance

A bot that works in one open plaza can fail in a narrow alley, Terrain arena or round transition. Organize regression scenarios by failure mechanism: perception, navigation clearance, movement ownership, combat eligibility, population replacement and reward settlement. Choose a few representative rigs and move families for each mechanism, then expand coverage when a new hero introduces a genuinely different requirement.

Use current map geometry and current approved movement. Historical arena offsets and bounds are useful clues, but rebuilding a map can invalidate them. Include both waiting FFA behavior and actual queued matches, plus modes where filler bots should be absent. Test real multi-client arrival and departure separately from synthetic population-policy calls.

A failure of the matrix is declaring all heroes supported because each spawned once. Spawning does not prove grapples, held releases, parry cues, costume collision or cleanup work correctly. Record support levels explicitly: policy eligibility, successful construction, isolated action checks and observed multiplayer behavior. Unsupported cinematic initiation should remain a limitation rather than be hidden by a fallback.

For each scenario, capture the expected invariant, observed result, environment and remaining gap. Verify no non-G action stuns or knocks down, no replacement inherits score, and no old callback controls a new actor. This note supplies a future regression plan; the present research did not run Studio, alter bots or claim new runtime passes.

Basis: Studio offers distinct testing modes for multiplayer verification. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Decision traces that explain why a bot hesitated](Decision%20traces%20that%20explain%20why%20a%20bot%20hesitated.md), [Navigation agent clearance for varied hero rigs](Navigation%20agent%20clearance%20for%20varied%20hero%20rigs.md), [Population replacement without identity inheritance](Population%20replacement%20without%20identity%20inheritance.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)
