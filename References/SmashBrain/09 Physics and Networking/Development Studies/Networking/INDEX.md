---
title: "Networking development research"
tags: [index, development, engineering]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Networking

These notes answer distinct production questions for SMASH Universe. They are researched guidance, not installed changes. Follow current owner rules, inspect current scripts before any future implementation, and preserve only-G stun/knockdown, approved locomotion and the Theme089/Inked Steel UI. Proposed validation scenarios have not been run.

## Define accepted commands

Establish identity, ordering and cancellation before optimizing message size.

- [Combat intent as the network contract](Combat%20intent%20as%20the%20network%20contract.md)
- [Sequence numbers and action identity](Sequence%20numbers%20and%20action%20identity.md)
- [Payload design before compression](Payload%20design%20before%20compression.md)
- [Remote function waits and bounded request recovery](Remote%20function%20waits%20and%20bounded%20request%20recovery.md)
- [Actor generations prevent stale network actions](Actor%20generations%20prevent%20stale%20network%20actions.md)

## Make combat readable across clients

Study the tradeoff between immediate presentation, authority and defender fairness.

- [Prediction that can be corrected without duplicate effects](Prediction%20that%20can%20be%20corrected%20without%20duplicate%20effects.md)
- [Remote fighter interpolation without changing move timing](Remote%20fighter%20interpolation%20without%20changing%20move%20timing.md)
- [Lag compensation as a bounded fairness decision](Lag%20compensation%20as%20a%20bounded%20fairness%20decision.md)
- [Clock domains for cooldowns deadlines and presentation](Clock%20domains%20for%20cooldowns%20deadlines%20and%20presentation.md)
- [Projectiles with separate visual and hit lifetimes](Projectiles%20with%20separate%20visual%20and%20hit%20lifetimes.md)
- [Physics ownership and gameplay authority](Physics%20ownership%20and%20gameplay%20authority.md)

## Keep views synchronized

Separate replaceable samples from consequential transitions and recoverable snapshots.

- [Unreliable streams for replaceable presentation state](Unreliable%20streams%20for%20replaceable%20presentation%20state.md)
- [Late join snapshots and incremental updates](Late%20join%20snapshots%20and%20incremental%20updates.md)
- [Interest management by gameplay relevance](Interest%20management%20by%20gameplay%20relevance.md)
- [Cinematic synchronization with phase and cancellation](Cinematic%20synchronization%20with%20phase%20and%20cancellation.md)

## Measure actual conditions

Use paired perspectives and repeatable scenes; one local client is insufficient evidence.

- [A latency laboratory for combat disagreements](A%20latency%20laboratory%20for%20combat%20disagreements.md)
- [Network observability with action correlation](Network%20observability%20with%20action%20correlation.md)
- [Bandwidth budgets based on scene consequences](Bandwidth%20budgets%20based%20on%20scene%20consequences.md)

## Evidence boundary

Official source links in each note establish narrowly stated platform capabilities. The proposed architecture, failure analysis and validation scenarios are original SMASH applications. Existing game notes supply dated context and must be compared with current scripts before implementation. No new runtime passes, service transactions, downloads or game changes are claimed.

Primary references used in this discipline: [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary), [Workspace time reference](https://create.roblox.com/docs/reference/engine/classes/Workspace#GetServerTimeNow), [Network ownership](https://create.roblox.com/docs/physics/network-ownership), [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [Raycasting](https://create.roblox.com/docs/workspace/raycasting), [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote), [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes), [UnreliableRemoteEvent reference](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent).

Related: [Development research](../../../14%20Studio%20Production/Knowledge/Development/INDEX.md), [Production pipeline and constraints](../../../14%20Studio%20Production/Knowledge/Topics/Production%20pipeline%20and%20constraints.md)

<!-- development:specialist -->
## Specialist and cross-discipline work

[Multiplayer Networking Specialist](../../../14%20Studio%20Production/Agents/Multiplayer%20Networking%20Specialist.md) applies this research with focused retrieval, deliverables and a competency challenge. Use [Production routes](../../../14%20Studio%20Production/Knowledge/Development/Production%20routes.md) when a problem spans multiple disciplines.
<!-- /development:specialist -->
