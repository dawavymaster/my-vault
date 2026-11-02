---
title: "Error boundaries that preserve useful failure information"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Error boundaries that preserve useful failure information

## SMASH production guidance

A protected call prevents one thrown error from escaping, but it does not define a recovery policy. Classify operations by consequence. A failed cosmetic sound may be skipped; a failed profile load must not quietly become a writable blank profile; a failed combat initialization should leave the actor unavailable rather than partially armed. Each boundary needs a named owner and a clear resulting state.

Return structured failures such as unavailable dependency, invalid request, stale generation and transient service failure. Preserve a diagnostic cause for developers while sending a concise player-facing message through the existing UI style. Avoid exposing raw payloads or personal information in logs. Include an operation identifier so a reported issue can be traced across services.

A dangerous pattern is wrapping an entire round loop in one protected call and continuing after arbitrary partial mutations. It may hide the original problem while leaving players locked or rewards half-applied. Prefer a small boundary around the yielding or fallible operation, followed by explicit cleanup and ownership checks.

Validate recovery by injecting a failure after each meaningful phase of initialization and settlement. Inspect the resulting roster, movement leases, inventory and UI state. Confirm repeated failures do not flood logs or create uncontrolled retries. Success means the system enters a coherent degraded state with a useful cause, not merely that the server stays running.

Basis: Scheduled work requires explicit lifetime handling. [Task library](https://create.roblox.com/docs/reference/engine/libraries/task). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Versioned schemas for shared payloads](Versioned%20schemas%20for%20shared%20payloads.md), [Bounded work queues for expensive operations](Bounded%20work%20queues%20for%20expensive%20operations.md), [Lifecycle scopes for characters rounds and effects](Lifecycle%20scopes%20for%20characters%20rounds%20and%20effects.md), [Project constraints and evidence freshness](../../../14%20Studio%20Production/Knowledge/Concepts/Project%20constraints%20and%20evidence%20freshness.md)
