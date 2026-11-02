---
title: "Streaming return without duplicate subscriptions"
date: 2026-10-25
tags: [smashbrain, research, engineering, streaming, lifecycle]
review_state: original-synthesis-primary-docs
runtime_tested: false
---

# Streaming return without duplicate subscriptions

## Production question and evidence

A world object works correctly on first encounter, then triggers its effect twice after the player leaves and returns. Roblox documents that stream-out can parent an instance to nil without destroying it in the same sense as `Destroy()`. Removal signals can fire, and local-only property changes can be lost when content returns. Streaming applies to Workspace descendants, not arbitrary storage containers. Source: [Instance streaming](https://create.roblox.com/docs/workspace/streaming), Roblox Creator Hub, technical behavior sections reviewed 2026-10-25.

## Original SMASH adaptation

Distinguish logical identity, instance presence and local binding lifetime. A logical arena object can remain part of server state while its client representation is temporarily absent. A local effect controller can be suspended or disposed while the logical object remains valid. Treating every removal as permanent deletion confuses those lifetimes; treating every return as an entirely unrelated object can create duplicate subscriptions and retained closures.

Use an explicit binder contract. Binding an available instance creates one local controller with owned connections and effects. Unbinding removes that controller's owned work and records that the representation is unavailable. Rebinding should be safe whether the same instance returns or a new representation appears for the same logical identity. A server-approved version or generation can distinguish an actual replacement from a temporary absence. Do not infer this identity from display names that can collide.

The hard case is an asynchronous setup operation. The binder starts loading a visual resource, the object streams away, and setup completes afterward. The callback must verify the binding generation before parenting effects or connecting events. Checking only that the instance variable is non-nil does not prove that the binding is still current. This is the same ownership principle as a pooled lease, applied to streamed representation.

## Concrete return-cycle exercise

For a future authorized test copy, use one environmental interactable and record binding generation, active controller count and pending setup count. Exercise first arrival, ordinary departure, rapid return, departure during setup and true server-side replacement. Expected behavior is at most one active local controller for the current representation and no completion callback attaching work to a retired binding.

Include a local-only visual customization in the scenario. If it disappears after stream-out, decide whether it is a transient decoration that should reset, or a presentation of durable logical state that the binder must reconstruct. Reapplying every property indiscriminately can overwrite a legitimate server update. The reconstruction should derive from current authoritative state and the current asset version, not a stale snapshot of the entire instance.

Streaming settings are not a substitute for lifecycle correctness. Making every model persistent might hide the return-cycle bug while increasing memory and replication obligations. Adding camera-related replication foci can help a specific directed view, but the documentation warns that extra foci add work. Any such design needs a bounded lifetime and measured necessity. This study proposes no live setting changes.

## Failure signatures and acceptance

Failures include duplicate interaction sounds after revisiting an area, lights left behind when their source disappears, callbacks retaining removed representations, and effects configured with obsolete attributes after a replacement. Inspect owned connections and controllers, not just visible instance counts. A stable scene hierarchy does not prove that no stale callbacks remain.

Acceptance requires idempotent binding, explicit unbinding, generation checks at asynchronous boundaries, and reconstruction from current state on return. Compare repeated cycles to the first arrival. Temporary absence must not become a new damage event or an excuse to reset a player's durable progression. A purely cosmetic binder should not decide authoritative outcomes.

Preserve the approved map and gameplay behavior. This research is about surviving content availability changes, not reorganizing the live place or broadening loading scope. The existing streaming and loading implementation must be inspected before any later correction because current notes may describe an earlier version.

## Claude task prompt

“Trace one streamed representation through bind, unavailable, return and replacement. Separate logical identity from instance and controller lifetime. Find asynchronous completions that can outlive their binding. Propose an idempotent reconstruction using current state, and verify controller/connection counts over repeated cycles without forcing the entire world persistent.”

Related: [EP08 Pooled effects and delayed expiry races](EP08%20Pooled%20effects%20and%20delayed%20expiry%20races.md), [EP10 First playable readiness beyond preload completion](EP10%20First%20playable%20readiness%20beyond%20preload%20completion.md), [EP11 Diagnostic traces with honest coverage](EP11%20Diagnostic%20traces%20with%20honest%20coverage.md), [Batch index](INDEX.md)
