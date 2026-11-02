---
title: "Physics ownership and gameplay authority"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Physics ownership and gameplay authority

## SMASH production guidance

Physics ownership determines who simulates an assembly; it does not determine who may award damage or currency. A player-controlled character can remain responsive while the server validates consequential actions. For bots and gameplay-critical objects, investigate whether explicit server ownership is appropriate, then measure the cost and observer smoothness. Do not assume server ownership automatically makes every interaction correct.

Ownership can change during anchoring, respawning, welding or an authored ability. A service that depends on a particular owner should re-establish that contract at lifecycle boundaries and verify the assembly it is actually controlling. Avoid continuously overriding unrelated assemblies because one character part was found by name.

A failure occurs when a projectile or melee prop owned by a client reports a touch that the server accepts as unquestioned damage. Another is reassigning an NPC assembly during an ultimate and forgetting to restore its intended policy afterward. Combat validation must remain independent of raw touch events and ownership transitions.

Use Studio ownership visualization in a future multi-client test. Inspect the attacker, target, temporary props and bot rigs before, during and after movement abilities. Compare responsiveness and jitter from both clients. The historical AI note records server ownership intentions, but current code and an actual session are needed to establish whether those intentions still hold.

Basis: Client-owned physics requires independent server validation. [Network ownership](https://create.roblox.com/docs/physics/network-ownership). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Projectiles with separate visual and hit lifetimes](Projectiles%20with%20separate%20visual%20and%20hit%20lifetimes.md), [Remote fighter interpolation without changing move timing](Remote%20fighter%20interpolation%20without%20changing%20move%20timing.md), [Movement ownership leases across combat systems](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Movement%20ownership%20leases%20across%20combat%20systems.md), [Arena AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md)

<!-- studio-authority-mode-scope -->
## Current architecture gate — 2026-10-17

The discussion above concerns classic distributed physics ownership. Current Roblox documentation also describes a server-authority/prediction architecture with different simulation/input contracts. Inspect the actual project's mode and API availability before applying either model; no migration is authorized by this note. Use the [network authority decision guide](../../Studio%20Playbook/Engineering%20and%20Physics/02%20Network%20authority%20prediction%20and%20trust.md) for the scope distinction and primary source. No current live mode was inspected for this research.
<!-- /studio-authority-mode-scope -->
