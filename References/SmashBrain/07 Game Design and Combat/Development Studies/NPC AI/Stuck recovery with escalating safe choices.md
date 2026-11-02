---
title: "Stuck recovery with escalating safe choices"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Stuck recovery with escalating safe choices

## SMASH production guidance

A bot can have a valid path and still make no useful progress because of crowding, geometry or a movement ownership bug. Detect stuckness from progress toward the current goal over time, while excluding intentional holds, recovery and cinematic control. A simple low-velocity check would incorrectly flag guarding or a committed attack.

Use an escalating response: renew the intended movement, try a checked local detour, reconsider the route, then choose another goal. Reserve respawn or repositioning for a clearly invalid state such as falling outside the arena, according to existing policy. Avoid teleporting a fighting bot merely to hide a navigation bug; that can create unfair combat outcomes.

A failure occurs when the recovery action itself resets the progress timer every frame, preventing escalation forever. Another is a detour that moves the actor off an edge because it only checks horizontal clearance. Track attempts with a goal revision and validate ground, slope and bounds before selecting the detour.

Validate corners, narrow doorways, actor crowds, a blocked spawn and an authored movement pause. Record time to recover, action chosen and whether combat permissions remained correct. Compare active hunting time with idle time under the same encounter. Current historical thresholds are not copied here because the appropriate values depend on actual rig speed, arena scale and observed failure patterns.

Basis: Ground and obstacle queries can validate recovery candidates. [Raycasting](https://create.roblox.com/docs/workspace/raycasting). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Blocked-route recovery that respects forward progress](Blocked-route%20recovery%20that%20respects%20forward%20progress.md), [Terrain-aware spawn validation and separation](Terrain-aware%20spawn%20validation%20and%20separation.md), [Decision traces that explain why a bot hesitated](Decision%20traces%20that%20explain%20why%20a%20bot%20hesitated.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)
