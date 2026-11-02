---
title: "Late-join snapshots with a gap recovery path"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "replication"]
status: research-study
implementation_tested: false
---

# Late-join snapshots with a gap recovery path

## Production failure

A spectator joins during a long effect. The client receives a “move effect to position” update before it receives the effect's creation state, so it discards the update. Later it receives an old creation snapshot after the effect has already ended and resurrects the visual indefinitely. Ordinary tests pass because both clients joined before the first ability began.

This exercise designs a baseline-and-update protocol with explicit gap recovery and terminal identity. It concerns state reconstruction, not replaying every historical event. A new client needs the relevant current state and a reliable way to learn that an object or action has ended.

## Source evidence

[Roblox's UnreliableRemoteEvent reference](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent) describes unordered, lossy delivery appropriate to replaceable transient information. That is insufficient by itself for a lifecycle transition whose loss would leave a permanent effect. The snapshot, revision, and recovery scheme below is original SMASH guidance.

## Original SMASH adaptation

Give the reconstructed domain a generation and monotonic revision. A baseline declares the state at revision R, its schema, and which participant or visibility scope it covers. Updates refer to that domain and generation. An object identity includes its creation generation so reusing a short numeric identifier cannot accidentally connect an old cleanup to a new object.

Distinguish replaceable values from non-replaceable transitions. A recent effect position can supersede an older position. Creation, authoritative phase changes, and termination require a protocol that preserves lifecycle meaning. Do not assume ordering between different communication paths unless the current engine contract explicitly provides it; design the application state machine to reject stale messages.

Include tombstones or another bounded record of terminal identities where late creation data can arrive. A terminal record prevents an older baseline or delayed create message from reviving an ended action. Retention needs a policy tied to possible outstanding messages and baseline generation; an unbounded tombstone table creates a long-session leak.

## Concrete exercise

Use a fake transport that can reorder, duplicate, omit, and delay messages. Produce baseline R10, creation R11, position updates, and termination R14. Deliver termination before the baseline, then deliver the old creation. Expected behavior is a correct terminal result for that identity, followed by normal handling of a fresh independent effect.

In a second trial, deliver an update whose required predecessor is missing. The client should enter a bounded recovery path: request or await an authoritative current baseline according to the designed protocol, while avoiding a misleading confirmed visual state. Do not buffer unlimited future updates in hope that the missing one eventually arrives.

Create a new baseline while updates continue. Define the handoff so the client does not apply one update twice or miss the gap between snapshot capture and activation. The server or state owner should identify the baseline revision clearly; a timestamp alone does not prove which mutations it includes.

## Presentation during reconstruction

Decide which visuals may be reconstructed partway through their lifetime. A persistent aura may resume at the current phase, while a one-frame impact flash should not replay minutes late. A cinematic camera cut may be inappropriate for a late spectator even when the actor state is valid. Separate mechanical state reconstruction from authored presentation policy.

For a long R6 cutscene, a late joiner may need the current pose sample, action phase, and remaining duration, but cannot infer all of them from an effect's world position. The protocol should expose the minimum necessary stable state rather than sending an entire animation history. Preserve the directed control handoff and existing locomotion rules.

If required assets are unavailable, keep the readiness result distinct from protocol correctness. A client can have the right state and still fail to display it. Conversely, all assets can load while the client holds an obsolete state. Connect the diagnostic receipts without treating one as proof of the other.

## Acceptance and Claude task prompt

A pass converges to the authoritative current state after the declared recovery path under reordered, missing, duplicated, and stale messages. It never resurrects ended identities, bounds buffering and tombstones, and preserves valid new actions after recovery. Report the loss and delay model tested; a finite synthetic transport suite is not proof against every production network condition.

Include a snapshot whose schema the client does not support. The safe outcome must be explicit and must not interpret unknown fields as zero or apply a half-decoded state. Recovery messages themselves need rate and size bounds so a gap cannot produce a request storm.

“Build a fake transport rehearsal for one persistent ability visual. Define baseline revision, generation, lifecycle transitions, replaceable updates, and terminal retention. Demonstrate termination-before-create, a missing predecessor, a baseline captured during updates, and unsupported schema. Keep late-join presentation and asset readiness separate from state correctness.”

Related: [Readiness outcomes](09%20Per-participant%20asset%20readiness%20outcome%20ledgers.md) · [Charge epochs](03%20Charge%20release%20across%20round%20boundaries.md) · [Index](INDEX.md).
