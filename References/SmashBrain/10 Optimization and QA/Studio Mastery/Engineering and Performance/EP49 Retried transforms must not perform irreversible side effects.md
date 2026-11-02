---
title: "EP49 Retried transforms must not perform irreversible side effects"
date: 2026-10-25
tags: [smashbrain, engineering, persistence, session007]
review_state: primary-source-synthesis-with-isolated-fault-models
---

# EP49 Retried transforms must not perform irreversible side effects

## Narrow primary evidence

Roblox documents that UpdateAsync may invoke its transform again after another server changes the key, discarding an earlier transform result. The callback cannot yield, returning nil cancels the update, and existing user IDs/metadata need to be returned when preserving them. These are callback semantics, not a guarantee that arbitrary external side effects will be undone. [GlobalDataStore.UpdateAsync](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore#UpdateAsync).

## Original failure to investigate

A match reward transform calculates the new balance and also sends a celebration, grants an unrelated object or appends to an external log. A competing writer forces the transform to run again. The final stored balance can be correct while the external action happens twice. A test that checks only the final balance reports success and misses the actual player-facing defect.

Keep the transform focused on deriving a proposed value from the supplied current value and a stable operation description. Generate the operation identity and any required random decision before entering the retryable callback, under the appropriate authoritative policy. Reuse the same description when retrying an ambiguous outcome. Creating a fresh identity on every retry turns one intended award into several apparently different awards.

The transform should not mutate the supplied record in place or rely on a captured stale profile as its authoritative base. Preserve unrelated fields through the existing schema policy. If the callback uses metadata or associated user IDs, make their preservation explicit in the deployed wrapper. The local witness models one value envelope only; it does not exercise Roblox's separate metadata return slots, so those require a separate service-adapter review.

## Executed interleaving evidence

The new Python artifact enumerates all twenty order-preserving interleavings of two actors, each performing read, transform and commit. Its compare-and-set cell causes a rejected proposal to be recomputed from the new current value. This is a deliberately small concurrency model inspired by the documented retry condition, not a reproduction of Roblox's storage backend.

For two distinct operations awarding ten and twenty, every enumerated schedule finishes with thirty. For two attempts using the same operation identity and amount, every schedule finishes with ten. Some schedules require three transform invocations across the two callers. A deliberately defective external-notice control emits more notices than durable awards because notices from discarded proposals cannot be retracted.

This gives Claude a useful diagnostic distinction: a state invariant can pass while an effect invariant fails. The model also rejects the same identity paired with a different amount, preserves unknown fields, and leaves its input snapshot unchanged. These tests are actual offline executions. They do not prove the live save module is idempotent or that twenty schedules cover every real failure.

## Commit evidence and presentation

Triggering a celebration after a successful API response is better than doing it in the transform, but still needs a presentation identity. A response can be lost after commitment, and a later recovery can rediscover an award that was already displayed. Keep durable entitlement, acknowledgement and optional celebration as related but separate states. The player must retain the entitlement even if a cosmetic notification is suppressed or the connection closes.

Do not interpret this as permission to split a balance and its deduplication marker into separate keys. If the two values must change together, use a consistency boundary the existing persistence system actually supports. A callback that safely updates one key does not make a second independent key part of the same transaction. Cross-key designs require their own recovery protocol, not an optimistic comment saying the writes are atomic.

## Failure signatures and acceptance

Investigate repeated celebration with a single stored award, unknown-field disappearance after an otherwise successful save, and an operation identity that changes across retry logs. Record transform invocation count separately from logical operation count and durable commit observation. A single user action can legitimately invoke the transform more than once; counting callbacks as purchases or rewards corrupts diagnostics.

Acceptance requires the final entitlement invariant, stable operation identity, no irreversible callback-side action, preservation of fields outside the operation's ownership and a clear response to identity/payload mismatch. Keep the current progression system and gameplay unchanged during research. If a candidate changes retry behavior, reproduce a conflict before approving it; do not accept a single sequential happy-path test as evidence.

## Claude task prompt

Inspect one existing UpdateAsync transform and list every captured dependency and external side effect. Build a bounded two-writer conflict fixture. Demonstrate the unsafe external-notice result as well as the final stored value. Keep the callback pure, preserve metadata through the real adapter, and explain how durable entitlement is distinguished from optional presentation. Report which interleavings were tested and which platform semantics remain unverified.

Related: [EP50 An errored save is an unknown outcome not an empty profile](EP50%20An%20errored%20save%20is%20an%20unknown%20outcome%20not%20an%20empty%20profile.md), [EP52 Purchase acknowledgement follows durable entitlement evidence](EP52%20Purchase%20acknowledgement%20follows%20durable%20entitlement%20evidence.md), [EP48 Parallel query proposals need a serial correctness boundary](EP48%20Parallel%20query%20proposals%20need%20a%20serial%20correctness%20boundary.md), [Persistence fault witness guide](Tools/Persistence%20fault%20witness%20guide.md), [INDEX](INDEX.md)
