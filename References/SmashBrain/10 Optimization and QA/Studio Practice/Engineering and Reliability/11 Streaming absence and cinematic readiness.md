---
title: "Streaming absence and cinematic readiness"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Streaming absence and cinematic readiness

## Evidence and scope

Roblox's **Instance streaming** documentation distinguishes a streamed-out instance from a destroyed one, explains model streaming modes, and notes the cost of extra replication foci. It also states that client physics simulation is limited to streamed areas. [Official documentation](https://create.roblox.com/docs/workspace/streaming).

Review mode: technical behavior, model controls, replication focus, and debugging sections read. Current API availability must still be checked in the target Studio version before implementation. No streaming settings or live camera were modified.

## Original SMASH adaptation: absence is a state, not an outcome

A client that cannot currently see an actor or stage object does not know that it died, despawned permanently, or stopped participating in an action. Keep authoritative entity state separate from the local representation. A cinematic controller should be able to say “the action exists, but this representation is not ready” without manufacturing a new gameplay result.

Use stable entity and action identities, then bind available local instances to those identities. A reappearing representation must not replay every old one-shot cue. Persistent cues, such as a still-active beam, may need reconstruction from current action phase. Expired cues, such as an opening spark, should remain expired. The correct policy depends on the effect and must be authored rather than inferred from whichever instance arrived last.

Do not solve every missing reference with an unbounded wait. A camera waiting forever for a prop can strand the player. Define readiness criteria, a bounded wait, cancellation, and a fallback composition. A fallback should preserve gameplay information and return control safely; it should not grant damage or move participants simply because a decorative set is unavailable.

## Concrete scenario: camera cut to a distant finishing shot

Suppose an authored camera moves to a distant stage while the player remains elsewhere. Before the cut, identify which content is essential: the attacker representation, victim representation if allowed, contact surface, and a small set of composition anchors. Decorative skyline detail is a different tier. Determine whether the current project's streaming approach can make the essentials available within the expected preparation window.

If a temporary additional focus is appropriate and supported, give it an owner and lifetime. Remove it when the shot ends or cancels. Do not leave a focus behind after every ultimate, since that can accumulate a cost unrelated to what the player currently sees. A focus request is not itself proof that all desired assets have arrived; the controller still needs observable readiness conditions.

If essentials are late, prefer a closer fallback shot using already available content. For a competitive action, do not delay the authoritative threat until a low-memory client finishes loading decoration. Design the presentation to follow the actual gameplay state and clearly record any intentionally skipped cosmetic beat. This is one reason cinematic direction must include recovery and fallback behavior, not only the ideal camera path.

## Failure signatures

A cutscene works near spawn but fails at a distant location: inspect content availability and focus. A beam disconnects after leaving and returning: inspect rebinding and persistent-cue reconstruction. An opening flash repeats each time an actor streams in: inspect cue identity and phase. Memory grows after repeated ultimates: inspect retained focus owners and references. A missing prop causes permanent input lock: inspect unbounded readiness waits and cancellation.

## Acceptance checks

Test early entry, late entry, temporary absence, actor replacement, cancellation while waiting, and a low-detail fallback. Capture the action's authoritative phase alongside local readiness. Verify that visual reconstruction creates no second damage event and that cleanup releases only resources owned by the current action. Record both the successful ideal shot and at least one constrained fallback.

For Blender-authored sets, classify exported pieces by cinematic necessity and visibility rather than making one enormous inseparable object by default. The actual import and streaming structure must be verified after delivery. A complete source scene does not prove that every client has the same scene at the moment the camera cuts.

## Claude handoff

Ask: “List the essential shot dependencies, how their availability is observed, the maximum preparation policy, and the exact fallback if they are missing. Show how a late observer reconstructs the current phase without replaying expired cues.” Preserve the accepted UI style and locomotion behavior during all exits. This turns loading uncertainty into a directed production decision rather than a random cinematic bug.

Related: [Resource leases](05%20Resource%20leases%20and%20stale%20callbacks.md) · [Performance](04%20Performance%20budgets%20and%20worst%20moments.md) · [Prediction](03%20Prediction%20without%20false%20contact.md) · [Index](INDEX.md).
