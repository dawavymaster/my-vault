---
title: "Direct steering without fighting authored movement"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Direct steering without fighting authored movement

## SMASH production guidance

A bot often needs only a short safe movement toward a visible opponent, while pathfinding handles longer or obstructed travel. Keep local steering and route following under one movement owner so they do not issue contradictory destinations. Facing, locomotion and attack motion should cooperate through explicit authority rather than each frame overwriting the root transform.

The historical SMASH AI note records a move from root-CFrame turning to AlignOrientation steering. Treat that as a reason to preserve and inspect the current solution, not to reinstall the older approach. During an approved movement ability, G control effect or cinematic, ordinary steering should yield and later resume only if its goal remains valid.

A failure occurs when the bot repeatedly updates facing in a way that cancels its movement command, producing an apparently fast WalkSpeed but little actual travel. Another is snapping the rig toward each new target sample, making observers see jitter even when path progress is correct. Smoothness must preserve the authored attack's snap.

Validate a moving target crossing the bot's front, ordinary pursuit during M1, a dash, a cinematic interruption and resumption after cancellation. Record actual displacement, facing changes and the active movement owner. Observe a remote client as well as the server. This note proposes coordination checks while preserving approved locomotion and current hero movement behavior.

Basis: Humanoid movement and rotation controls interact with navigation. [Humanoid reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#MoveTo). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Movement ownership leases across combat systems](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Movement%20ownership%20leases%20across%20combat%20systems.md), [Tactical spacing around approved move ranges](Tactical%20spacing%20around%20approved%20move%20ranges.md), [Remote fighter interpolation without changing move timing](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Remote%20fighter%20interpolation%20without%20changing%20move%20timing.md), [Movement and speed tiers](../../SMASH%20Systems/Movement%20and%20speed%20tiers.md)
