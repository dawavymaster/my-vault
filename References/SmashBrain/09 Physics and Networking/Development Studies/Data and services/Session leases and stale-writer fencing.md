---
title: "Session leases and stale-writer fencing"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Session leases and stale-writer fencing

## SMASH production guidance

A session lease coordinates which server may write a player's profile. It should have an owner identity, expiry policy and a token checked on every save. Merely acquiring a lease once at join is insufficient: a server can stall, lose ownership and resume with an old in-memory profile. Its later write must be rejected rather than overwrite the new owner's progress.

Renew ownership through the same controlled writer that saves profile state, and treat renewal failure according to evidence. A transient request error is not automatically proof that another server owns the profile; a conflicting token is stronger evidence. Stop consequential mutations when ownership is genuinely lost and expose a coherent player state.

A failure occurs when the old server releases the new server's lease because cleanup only checks the user ID. Another is using a short expiry without measuring save delays, making normal congestion look like abandonment. Historical lease durations are project records, not recommendations for every workload.

Validate two simulated servers competing for one test profile. Delay the first writer beyond the proposed lease window, acquire ownership from the second, then release the first writer's delayed save and cleanup. The second profile must remain unchanged. Also verify recovery after a crashed owner and preservation of metadata. This is a proposed fault-injection exercise, not a production lease audit.

Basis: Session locking addresses overlapping server sessions. [Player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Profile lifecycle from loading to released ownership](Profile%20lifecycle%20from%20loading%20to%20released%20ownership.md), [Idempotent transactions under ambiguous retries](Idempotent%20transactions%20under%20ambiguous%20retries.md), [Shutdown draining and the limits of final saves](Shutdown%20draining%20and%20the%20limits%20of%20final%20saves.md), [Data and persistence](../../SMASH%20Production/Data%20and%20persistence.md)
