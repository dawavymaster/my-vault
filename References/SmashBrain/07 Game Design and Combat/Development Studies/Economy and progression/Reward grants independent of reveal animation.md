---
title: "Reward grants independent of reveal animation"
tags: [development, product, economy-and-progression ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Reward grants independent of reveal animation

A reward reveal is a presentation of an outcome, not the event that should determine whether the outcome exists. The player may skip, disconnect or lose focus while a card opens. A robust product promise needs to explain how earned ownership and currency survive those interruptions.

For SMASH, distinguish reward eligibility, committed grant, inventory update and completed celebration. Historical notes describe atomic pack consumption and unlock/refund behavior, but the current implementation needs separate verification. Preserve the owner's real hero renders and reveal direction while treating animation timing as an optional viewing experience.

Failure cases include consuming a pack before its result is durably recorded, granting the same result again when the reveal restarts, or showing an exciting card that never appears in collection. Another failure is suppressing a duplicate explanation because the animation was skipped.

Validate a state table with interruption at every boundary: before request, after acceptance, after grant and during presentation. Reconstruct the expected inventory and balance after rejoin. Include a delayed save failure and repeated request. The interface should show known ownership and an honest pending state where necessary. This note does not prescribe a storage implementation; it defines the player-facing invariant that later engineering tests must prove without touching production data during research.

Research basis: [Roblox — Data stores](https://create.roblox.com/docs/cloud-services/data-stores) — persistent inventory data and failed network writes require explicit handling; [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Economy and progression index](INDEX.md), [Purchase pending is not purchase failure](Purchase%20pending%20is%20not%20purchase%20failure.md), [Currency sources and sinks as a ledger](Currency%20sources%20and%20sinks%20as%20a%20ledger.md), [Owned content and catalog migrations](Owned%20content%20and%20catalog%20migrations.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Idempotent transactions under ambiguous retries](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Idempotent%20transactions%20under%20ambiguous%20retries.md) — Durable grant identity protects entitlements when presentation ends or a request retries.
<!-- /development:bridge -->
