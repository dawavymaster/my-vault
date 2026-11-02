---
title: "Cancellation tokens across yielding operations"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Cancellation tokens across yielding operations

## SMASH production guidance

Cancellation is more than stopping a coroutine. A path request, profile load or asynchronous costume build may finish after the actor that requested it has disappeared. Give the operation a captured generation and a logical cancellation token. After every yield, recheck both before committing its result. The completion can be harmlessly discarded even when the underlying engine operation could not be interrupted.

Separate cancellation from failure. Cancellation means the result is no longer wanted; failure means the requested operation could not be completed. That distinction prevents a replaced filler bot from logging a scary navigation error or a leaving player from receiving an irrelevant retry notice. It also makes retries safer: a retry should inherit a valid owner, not revive a cancelled action.

The failure to look for is an old callback finding a new object with the same name. A character name or bot slot number is not an incarnation identifier. Capture the specific actor record and generation, then validate roster membership before changing movement or health.

Proposed tests should pause work just before and after its yield, close the scope, create a new actor in the same slot, and release the delayed result. Assert that the new actor is unchanged and the old operation releases its resources exactly once. This is a design for future tests; no asynchronous Studio scenario was executed during this research pass.

Basis: Task cancellation exists alongside scheduling APIs. [Task library](https://create.roblox.com/docs/reference/engine/libraries/task). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Lifecycle scopes for characters rounds and effects](Lifecycle%20scopes%20for%20characters%20rounds%20and%20effects.md), [State machines for legal combat transitions](State%20machines%20for%20legal%20combat%20transitions.md), [Bounded work queues for expensive operations](Bounded%20work%20queues%20for%20expensive%20operations.md), [Arena AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Reusable effect objects need a complete reset contract](../../../03%20VFX/Development%20Studies/VFX%20production/Reusable%20effect%20objects%20need%20a%20complete%20reset%20contract.md) — A reused visual object must reject callbacks that belong to its previous owner.
<!-- /development:bridge -->
