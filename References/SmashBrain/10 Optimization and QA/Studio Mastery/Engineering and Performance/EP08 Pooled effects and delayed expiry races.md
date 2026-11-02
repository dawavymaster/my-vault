---
title: "Pooled effects and delayed expiry races"
date: 2026-10-25
tags: [smashbrain, research, engineering, vfx, pooling, lifecycle]
review_state: original-synthesis-primary-docs
runtime_tested: false
---

# Pooled effects and delayed expiry races

## Production question and evidence

An effect works once, then a later activation vanishes early or inherits particles from the previous use. The relevant Roblox distinction is simple: disabling a ParticleEmitter prevents new automatic emission but does not remove existing particles; `Clear()` removes particles already emitted. `LockedToPart` controls whether living particles move with their source. Source: [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter), official creator-docs YAML descriptions for Enabled, Clear and LockedToPart reviewed 2026-10-25. The pooling design below is original and untested in Roblox.

## Original SMASH adaptation

Pooling changes object lifetime into lease lifetime. A pooled attachment can outlive many moves, but each activation may use it only during its own lease. The common delayed-expiry race is: action A borrows object 7, schedules a later cleanup, returns object 7 early, action B borrows object 7, then A's delayed cleanup disables B's effect. The object identity is unchanged, so checking only whether it still exists does not protect the new use.

Give every lease a generation token. Delayed work must compare the token it captured against the current lease before changing the pooled object. Returning a lease must invalidate that token, stop owned callbacks, and apply a declared reset policy. A second return should be harmless or explicitly reported; it must not make the same object available twice. This rule applies to beams, trails, lights and camera helpers as well as particle emitters.

Do not reset every effect in the same way. A flame trail may intentionally finish its particles after emission stops, while an interrupted teleport flash may need immediate removal. The authoring contract should distinguish “stop producing,” “finish naturally,” “cancel visibly,” and “return to pool.” Returning an object before its intended tail finishes can move living particles to another character if the effect is source-locked. That is an artistic and lifecycle failure, not merely an instance-count issue.

## Concrete adversarial exercise

Create a small state-machine sketch with one pooled slot. A leases it at time 0, schedules expiration at time 2, and returns at time 0.5. B leases it at time 0.6 and should remain active until time 2.6. At time 2, A's callback must observe a token mismatch and do nothing to B. Then repeat with A interrupted before its first emission, B cancelled before setup completes, and a duplicate return from A.

An illustrative guard is `if slot.leaseId ~= capturedLeaseId then return end`. That line is not a complete pool implementation. It does not establish who increments the token, whether a callback retains a destroyed parent, or whether a capacity limit is respected. The useful review is the whole acquire/configure/play/stop/reset/return protocol, with every asynchronous boundary identified.

Capacity should follow plausible concurrency and memory evidence. An unbounded pool can become a retained-memory leak even when no active effects remain. A hard pool cap also needs an overload policy: discard a low-priority embellishment, reuse a suitable idle slot, or decline an optional layer. Never let an effect allocation failure suppress authoritative damage or leave movement locked.

## Failure signatures and acceptance

Failures include a second use changing color unexpectedly, old particles following a new owner, lights remaining enabled after cancellation, duplicated callbacks, and a pool whose idle count grows after every round. Capture active leases, idle slots and pending owned work as separate counters. A stable object count can still hide active stale callbacks.

Acceptance requires lease-scoped delayed work, a role-specific visual reset, bounded retained capacity and clean cancellation at every setup stage. Repeated-use visual review must include natural tails and early cancellation, not only a stationary snapshot of an idle pool. The synthetic authority audit in this folder demonstrates generation-scoped lifecycle checking for a different ledger; it does not test a ParticleEmitter pool.

Preserve the nonmesh construction preference and the effect's directed timing. Pooling is an implementation choice, not a requirement to simplify every effect into identical bursts. Start with the one measured allocation or cleanup problem and retain the original visual baseline for regression comparison.

## Claude task prompt

“Trace a pooled effect through two overlapping leases and an old delayed cleanup. Specify token invalidation, reset semantics, capacity and overload behavior. Test cancellation before setup, after emission and during the tail in an isolated reproduction. Preserve authored visual timing and keep gameplay authority independent from cosmetic allocation.”

Related: [EP01 Authority epochs after a predicted impact](EP01%20Authority%20epochs%20after%20a%20predicted%20impact.md), [EP07 Nonmesh effects and screen coverage budgets](EP07%20Nonmesh%20effects%20and%20screen%20coverage%20budgets.md), [EP09 Streaming return without duplicate subscriptions](EP09%20Streaming%20return%20without%20duplicate%20subscriptions.md), [EP12 Auditing a synthetic authority ledger](EP12%20Auditing%20a%20synthetic%20authority%20ledger.md), [Batch index](INDEX.md)
