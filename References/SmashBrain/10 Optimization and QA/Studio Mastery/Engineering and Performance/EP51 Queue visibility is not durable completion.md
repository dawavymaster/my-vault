---
title: "EP51 Queue visibility is not durable completion"
date: 2026-10-25
tags: [smashbrain, engineering, persistence, session007]
review_state: primary-source-synthesis-with-isolated-fault-models
---

# EP51 Queue visibility is not durable completion

## Narrow source evidence

MemoryStoreQueue.ReadAsync temporarily hides items rather than deleting them. RemoveAsync uses the read identifier, and an attempt after the invisibility timeout has expired has no effect. Roblox's memory-store guidance says temporary data should not be used for records that must survive expiration. These facts make duplicate delivery and eventual expiry part of the design. [Queue reference](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreQueue), [Memory-store practices](https://create.roblox.com/docs/cloud-services/memory-stores/best-practices).

## Original failure sequence

A background worker takes a match-result job, applies the player's durable reward, then crashes before removing the queue item. After the invisibility interval, another worker receives it. If processing means blindly adding currency, the second worker grants twice. If the first worker removes the queue item before committing the reward, a crash in the opposite gap can lose the only work record.

Use an operation identity that survives redelivery. The durable consequence must be safe to recognize as already completed. Queue removal acknowledges handling of the temporary delivery; it is not the durable proof that the player owns the reward. Keep those identities and state transitions separate in both code and logs.

The familiar phrase at-least-once processing also needs a boundary. Temporary storage can expire before any worker handles an item. An expiry policy that is appropriate for a matchmaking request may be unacceptable as the sole record of a promised durable entitlement. A queue can transport work without being its permanent source of truth. If the design needs durable recovery after prolonged unavailability, establish that source explicitly.

## Executed crash-boundary witness

The offline queue model exposes one item with a declared expiry and visibility interval. Worker one claims it, commits an idempotent award and disappears before acknowledgement. Worker two claims the reappearing item and processes the same identity. The final balance contains one award, and the second valid acknowledgement removes the item.

A separate negative control acknowledges before work and then simulates a crash. The queue has no item left while the durable balance remains unchanged. Another test shows that an unprocessed temporary item can expire. Tests also demonstrate that an old claim identifier cannot remove a new claim and that the exact visibility boundary follows the declared model policy. No MemoryStore API was called, and the model does not emulate service ordering, priorities, partitions or throughput.

## Worker leases and slow work

A visibility interval does not grant unlimited exclusive ownership. If work can outlast it, another worker may start the same logical job. Do not merely increase the timeout until the common case stops failing. Measure processing duration and make duplicate handling correct first. Choose a practical timeout with an explicit slow-work policy, while remembering that longer hiding can delay recovery after a crashed worker.

An old worker can also resume after a new one has completed. Its durable mutation must still be guarded by the operation identity and current profile/session policy. An obsolete queue token should not be used to clean up a newer delivery. Record logical job ID and delivery/claim identity separately so a late log line can be interpreted correctly.

## Backpressure and expiration

Track oldest useful job age, redelivery count, durable completion and acknowledgement outcome. Queue depth alone can be misleading: a small queue full of expired usefulness is not healthy, while a large but rapidly draining queue may be within the supported envelope. Distinguish jobs that can be safely dropped from promises that require a durable pending record and a recovery process.

If a permanent pending record is used, its publication to the queue has its own crash gap. A repair scan or other supported outbox process must discover pending work whose queue publication failed. Do not claim atomicity between a DataStore write and a MemoryStore add. The chosen existing framework may already provide a recovery route; inspect it before introducing another system.

## Acceptance and Claude task prompt

Draw the crash points before claim, after claim, after durable work and before/after acknowledgement. Reproduce duplicate delivery and acknowledge-before-work loss with fake services. Include item expiry and an old worker resuming. Prove the durable consequence converges under retry, and identify what recovers unpublished or expired work. Do not turn a temporary queue into the only copy of player ownership, and do not claim the offline lease model establishes live service reliability.

Related: [EP49 Retried transforms must not perform irreversible side effects](EP49%20Retried%20transforms%20must%20not%20perform%20irreversible%20side%20effects.md), [EP50 An errored save is an unknown outcome not an empty profile](EP50%20An%20errored%20save%20is%20an%20unknown%20outcome%20not%20an%20empty%20profile.md), [EP55 Backfill checkpoints must share capacity with live saves](EP55%20Backfill%20checkpoints%20must%20share%20capacity%20with%20live%20saves.md), [Persistence fault witness guide](Tools/Persistence%20fault%20witness%20guide.md), [INDEX](INDEX.md)
