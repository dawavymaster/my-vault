---
title: "EP54 Shutdown saving needs bounded admission and honest unfinished work"
date: 2026-10-25
tags: [smashbrain, engineering, persistence, session007]
review_state: primary-source-synthesis-with-isolated-fault-models
---

# EP54 Shutdown saving needs bounded admission and honest unfinished work

## Primary operational boundary

Roblox documents that BindToClose functions run concurrently and the server waits up to thirty seconds for them before shutdown. GetRequestBudgetForRequestType reports currently available budget. Data-store limits and retry guidance separately describe throttling and bounded, ordered retries. These are constraints on a save opportunity, not proof that every pending record will be persisted. [BindToClose](https://create.roblox.com/docs/reference/engine/classes/DataModel#BindToClose), [Budget API](https://create.roblox.com/docs/reference/engine/classes/DataStoreService#GetRequestBudgetForRequestType), [Limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits).

## Original failure case

A server accumulates unsaved changes throughout a long session and starts one new save task per player during shutdown. All tasks retry immediately on failure. The resulting burst consumes limited service capacity, callbacks wait, and the deadline arrives with some writes still ambiguous. A log line saying that shutdown saving started becomes the only evidence, yet the UI later implies everything was saved.

Treat shutdown as the final bounded opportunity in a normal persistence lifecycle. Periodic saves and meaningful durable checkpoints reduce the work that remains. Shutdown should not be the first time a critical entitlement is made durable. The correct cadence depends on the existing session-lock, request budget and progression design; do not copy a universal interval from a sample into the live project.

## Admission, ordering and overlapping close paths

Player removal and server shutdown can both ask to finalize the same profile. Use the current profile owner to coalesce those requests and preserve their per-key ordering. Starting two independent finalizers can produce duplicate retries or release ownership before another finalizer finishes. A local state such as releasing should prevent new ordinary mutations while allowing the existing save owner to complete its defined work.

A budget observation is not a reservation. Other work can consume capacity between checking and issuing a request. Keep error handling even when a budget check looked healthy. Limit concurrent requests according to the actual adapter and measured workload, and distinguish queued, issued, committed, verified and unresolved records. A cap of ten workers in a hypothetical fixture is a test parameter, not a production recommendation.

## Retry policy under a deadline

Roblox's best practices recommend backoff with jitter, attempt caps and per-key retry order. They also warn that a failed write can have an unknown outcome. A shutdown retry policy must account for both the deadline and ambiguity; it cannot blindly declare failure and submit a new logical reward. [Data-store practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices).

Stop admitting work that cannot usefully complete under the chosen policy, but do not call that work saved. A deadline-aware scheduler should record what remains and why. Cancellation of a local waiting coroutine does not establish that an already issued backend operation was cancelled. Keep unresolved operation identities available to the recovery design rather than resetting them on the next join.

Do not sleep for the entire shutdown window just to keep the process alive. Tie completion to actual owned tasks and retain enough time for required finalization. Conversely, returning immediately after spawning unowned background coroutines can allow shutdown before they finish. The exact deployed framework may already manage these lifetimes; inspect it before introducing another layer.

## Falsifiable isolated rehearsal

Build a fake adapter that assigns declared durations and outcomes to saves: success, pre-commit failure, post-commit error, throttling and indefinite delay. Simulate simultaneous player removal and shutdown, with new mutations refused once release begins. Record the timeline and final evidence state for each logical profile. Vary the worker cap and workload ordering, retaining the same fixture inputs.

This session's persistence artifact covers the pre/post-commit ambiguity used by such a rehearsal. It does not execute BindToClose or simulate Roblox's service capacity. No actual shutdown duration, save throughput or completion rate was measured. A future engine pilot must identify its exact environment and avoid touching real profiles.

## Acceptance and Claude task prompt

Inspect the current finalization owner and its overlap with autosave and PlayerRemoving. Rehearse a deadline with mixed outcomes and identify every record that remains unknown. Verify per-key ordering, no duplicate finalizer, no false saved status and a supported next-session recovery path. Preserve authoritative operation identities. Report completion coverage by evidence state and never turn a deadline, coroutine exit or started-task count into a durability guarantee.

Related: [EP50 An errored save is an unknown outcome not an empty profile](EP50%20An%20errored%20save%20is%20an%20unknown%20outcome%20not%20an%20empty%20profile.md), [EP51 Queue visibility is not durable completion](EP51%20Queue%20visibility%20is%20not%20durable%20completion.md), [EP55 Backfill checkpoints must share capacity with live saves](EP55%20Backfill%20checkpoints%20must%20share%20capacity%20with%20live%20saves.md), [Persistence fault witness guide](Tools/Persistence%20fault%20witness%20guide.md), [INDEX](INDEX.md)
