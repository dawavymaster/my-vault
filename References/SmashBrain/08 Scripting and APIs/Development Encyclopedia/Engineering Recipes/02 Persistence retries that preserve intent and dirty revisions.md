---
title: "02 Persistence retries that preserve intent and dirty revisions"
tags: [research, engineering, roblox, development-encyclopedia]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# 02 Persistence retries that preserve intent and dirty revisions

## What must survive a retry

A retry is safe only when repeating the operation preserves its intended meaning. Saving an immutable profile revision is different from adding currency again. A transport timeout may leave the caller uncertain whether the server accepted a write. Consequently, retry design begins with an operation identifier, the desired durable state and a policy for duplicate execution. Adding a pcall around a write is error containment, not a persistence architecture.

For SMASH, keep authoritative progression separate from cinematic presentation. A cutscene completion should not create a second reward because its last camera event was received twice. Do not infer durable completion from an effect finishing on one client. The owning server service decides the state transition and retains the information needed to resolve an uncertain write. This note proposes a fixture for that service; it does not claim that the existing game's profile library was audited.

## Evidence and changing limits

The Roblox Services team's DataStores Access and Storage Updates post includes later changes to request categories and experience-level limits. The current error-codes-and-limits documentation is the operational reference, while the announcement explains the migration. GlobalDataStore documentation specifies that UpdateAsync can rerun its transformation after a conflict and that the callback cannot yield. Therefore the transform must not perform an external grant, remote notification or network call whose repetition would be harmful. Specific quota numbers should be retrieved for the current API family rather than memorized from an old forum guide.

## An original revision discipline

Maintain latest revision and acknowledged durable revision separately. When the player earns approved progress, increment latest revision and capture a serializable immutable snapshot. If revision seven is being saved while revision eight is created, acknowledgement of seven must leave the profile dirty. The accompanying RevisionBuffer module demonstrates this accounting. It does not copy the profile, lock a key, resolve competing servers or write a datastore. Its small scope is intentional: test the bookkeeping without pretending it guarantees an entire persistence system.

A single writer should own each profile's local save queue. Coalesce superseded snapshots when the operation is state replacement, but do not silently discard ordered financial or inventory transitions. A saving function receives the snapshot and revision together. On successful confirmation it acknowledges that exact revision. On failure it leaves the state dirty and schedules another attempt according to the operation's classification. Calling acknowledge with whatever revision happens to be latest after the request returns is an important race to prohibit.

## Bounded retry scheduling

The RetrySchedule module calculates a delay from attempt number, base delay, ceiling and injected random value. It performs no yielding and makes no service call. The result grows exponentially until capped, with equal jitter inside the upper half of the current interval. This distribution avoids a zero-delay retry while still separating clients or profiles that failed together. It is an original choice for the fixture, not a Roblox requirement or a magic response to every service error.

The caller must additionally enforce a maximum attempt count, an absolute deadline, cancellation and a global concurrency limit. Waiting longer is useful for a transient quota problem but pointless for an invalid schema or oversized value. Preserve the original failure category rather than retrying every exception identically. Before each attempt, check whether the profile is still owned by this server session and whether a newer suitable snapshot supersedes it. Do not keep a departed player's obsolete closure alive indefinitely.

## Shutdown and ambiguous outcomes

Treat shutdown as a bounded drain of already-understood work. Stop taking new consequential operations, capture dirty revisions and coordinate leave handling with the global shutdown path. Two concurrent final saves can undermine otherwise sound revision accounting. A final callback is not a guarantee against crashes or forced termination. Periodic durable progress and an explicit session ownership design must carry the loss model.

If a write times out, avoid immediately presenting a false success or a false permanent failure. A recovery view can say that progress is still syncing while gameplay policy restricts dependent transactions. The exact player-facing text belongs to the approved UI system. Recovery must not create a fresh default profile over an unread existing profile. Separate failed load, known empty profile and successful load into distinct states with distinct write permission.

## Evidence that would justify adoption

The offline tests prove that an older acknowledgement leaves newer edits dirty, acknowledgement cannot move durable revision backwards, future and malformed revisions are rejected, and delay calculations obey their bounds. They do not simulate Roblox throttling, cross-server contention or uncertain completion. Required engine fixtures include two writers competing for the same test key, a transform called more than once, a player leaving during an in-flight write, and shutdown during retry backoff.

Record the durable final value and revision after every fixture, not simply the absence of errors. Add an operation trace that distinguishes scheduled, started, returned, acknowledged and superseded. A useful failure artifact lets the reviewer determine whether the operation was safe to repeat. Only then consider integration into the current profile system, after comparing its existing locking and retry behavior to this proposal. Replacing a mature library with a short illustrative snippet would lose essential guarantees.

## Sources evaluated

- [DataStore changes](https://devforum.roblox.com/t/datastores-access-and-storage-updates/3597255/)
- [Current service limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits)
- [GlobalDataStore contract](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore)

Evidence: rendered original DevForum author posts and primary documentation, with scope recorded in [source receipts](Records/source-receipts.json). Original production proposals are not Roblox guarantees. The [offline test log](Records/luau-tests.txt) covers six local modules only; no live-game or engine adapter tests were run.

Pinned local API retrieval: [GlobalDataStore](../Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) · [DataStoreService](../Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreService.md). Imported source status does not imply runtime verification.

Related: [Engineering index](INDEX.md) · [Secure ability requests and a measurable rejection budget](01%20Secure%20ability%20requests%20and%20a%20measurable%20rejection%20budget.md) · [Bounded observability that explains a bad cinematic](09%20Bounded%20observability%20that%20explains%20a%20bad%20cinematic.md) · [Luau types express contracts but do not validate hostile data](10%20Luau%20types%20express%20contracts%20but%20do%20not%20validate%20hostile%20data.md) · [Six reusable Luau helpers with explicit adoption limits](12%20Six%20reusable%20Luau%20helpers%20with%20explicit%20adoption%20limits.md) · [Shutdown draining and the limits of final saves](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Shutdown%20draining%20and%20the%20limits%20of%20final%20saves.md) · [Session leases and stale-writer fencing](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Session%20leases%20and%20stale-writer%20fencing.md)
