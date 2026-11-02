---
title: "Module contracts that isolate combat policy"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Module contracts that isolate combat policy

## SMASH production guidance

A combat module becomes difficult to change when it simultaneously reads input, chooses targets, mutates health, awards Credits and starts camera effects. The useful boundary is a decision with a named owner. In a future authorized refactor, keep command acceptance, combat resolution, reward settlement and presentation adapters independently inspectable. A small public surface should describe inputs, returned outcomes, possible failure reasons and whether an operation can yield.

For SMASH, the damage resolver should receive a validated actor and approved move definition, then return an outcome that other systems consume. It should not discover a player's shop profile while resolving a punch. Likewise, a cosmetic callback must not become the only route to recording a hit. Explicitly represent the source slot so only G can request stun or knockdown; do not infer control permission from a visually heavy animation.

A likely failure is a require cycle created when rewards import combat and combat imports rewards. Break the cycle through a narrow callback or queued result consumer, rather than hiding the same dependency in a global table. Validate the proposed boundary by listing every existing call site, running the same accepted and rejected intents through the adapter, and comparing damage, cooldown and reward records. Historical code maps help locate candidates, but current Studio source must establish actual dependencies before implementation.

Basis: ModuleScript provides reusable modules. [ModuleScript reference](https://create.roblox.com/docs/reference/engine/classes/ModuleScript). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Typed records for actors moves and outcomes](Typed%20records%20for%20actors%20moves%20and%20outcomes.md), [Boot order without require cycles](Boot%20order%20without%20require%20cycles.md), [Result events after authoritative mutation](Result%20events%20after%20authoritative%20mutation.md), [Code map](../../SMASH%20Production/Code%20map.md)
