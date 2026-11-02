---
title: "Resource leases and stale callbacks"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Resource leases and stale callbacks

## Evidence and scope

Roblox's **Improve performance** documentation identifies retained event connections and tables as memory risks, recommends explicit cleanup, and discusses pooling frequently recreated objects. These observations support auditing lifetimes; they do not establish that a particular cleanup library is installed or correct. [Official documentation](https://create.roblox.com/docs/performance-optimization/improve).

Review mode: script-memory, cleanup, and frequent-instantiation sections read. No new plugin installed, no live cleanup code run, and no memory leak claimed without a measurement. The design below is original SMASH guidance.

## Original SMASH adaptation: ownership must outlive neither action nor actor

An ability temporarily owns more than instances. It can own a camera override, input context, animation track, sound, effect object, target indicator, connection, scheduled callback, and a pending resource request. Keep those responsibilities in one action lifetime record even when the objects live in different containers. A successful finish and an interruption should both reach a well-defined release path.

Use an actor generation and an action generation to distinguish a current resource from one that merely has the same name. A callback must verify the generation immediately before applying a mutation, especially after a yield. Checking only when work starts is insufficient: the actor may die, the action may be cancelled, or a pooled effect may be reassigned while the callback waits.

Treat temporary overrides as leases. A lease has an owner, acquisition identity, intended scope, and release operation. Releasing an expired camera lease should not reset a camera now owned by a newer cutscene. Likewise, an old move must not restore a saved movement value over the approved locomotion controller's current state. Integration must use the existing ownership system where one exists; adding another independent owner would worsen the problem.

## Concrete scenario: pooled lightning with an old timer

Effect A is borrowed from a pool for a short attack. The attack cancels and A returns. A second action borrows the same object. The first action's delayed callback then disables A, cutting off the second action's lightning. This failure is possible even though the instance count stays perfectly bounded.

The proposed remedy is a borrow generation. Every callback captures the generation associated with its borrow. Before changing or returning the object, it compares that generation with the current one. A mismatch makes the callback inert. Reset the object's mutable properties before reuse, including attachments, enabled state, transparency, animation state, sound position, and custom attributes that affect behavior. Pooling without reset discipline trades allocation cost for state contamination.

The same concept applies to Blender automation jobs. A completed background render should not overwrite a newer preview with the same generic filename. Give each job a unique artifact identity, then promote the chosen result intentionally. Retain a clear link from the selected preview to the scene and settings that produced it. A stale output is an evidence problem even when no game object is involved.

## Failure signatures and measurements

Steadily increasing connection or table-entry counts suggest missing release paths. Constant instance count with intermittent visual corruption suggests pooled state or stale callbacks. A camera that resets after an unrelated action ends suggests unconditional cleanup. A defect that only occurs after several respawns suggests generation reuse or lingering subscriptions.

Measure a bounded cycle: acquire, run, cancel, release, idle. Repeat it enough to reveal a trend while distinguishing expected caches from leaks. Record owned resource counts and pending tasks, not only total memory. Garbage collection and engine caches can make total memory fluctuate, so a single higher reading is not proof of a leak. A stable total also does not prove every connection is correct.

## Acceptance checks and Claude handoff

Test normal completion, cancellation before load finishes, cancellation after contact, actor replacement, double release, and reuse before an old timer fires. A valid pass requires no mutation of the replacement owner and no abandoned resource. Cleanup should be safe to call more than once without creating a second consequence.

Ask Claude for the ownership table and one adversarial event ordering before implementation. Require that every asynchronous continuation names its validity condition. When the code uses an existing cleaner or promise library, inspect its actual semantics rather than assuming cancellation destroys all spawned work. This is targeted engineering that prevents twitchy playback and cutscene contamination while preserving current gameplay contracts.

Related: [Prediction](03%20Prediction%20without%20false%20contact.md) · [Performance](04%20Performance%20budgets%20and%20worst%20moments.md) · [Streaming](11%20Streaming%20absence%20and%20cinematic%20readiness.md) · [Index](INDEX.md).
