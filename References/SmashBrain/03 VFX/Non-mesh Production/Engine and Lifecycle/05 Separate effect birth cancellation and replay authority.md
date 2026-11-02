---
title: "Separate effect birth cancellation and replay authority"
date: 2026-10-16
tags: [vfx, non-mesh, lifecycle, cancellation, replay, ownership]
status: researched-production-guidance
implementation: false
---

# Separate effect birth cancellation and replay authority

## Every cast owns a lifetime

An effect needs more than an instruction to emit. Define its cast identity, phase origin, source and target references, quality choice, current state, and owner responsible for cleanup. Suggested states are pending, active, draining, cancelled, and retired. These are original design terms, not a claim that Roblox or Forge supplies this exact state machine.

Roblox animation markers can coordinate presentation through GetMarkerReachedSignal. Their arrival is not an authoritative combat decision. [Animation events](https://create.roblox.com/docs/animation/events). ParticleEmitter distinguishes stopping future automatic emission from clearing already emitted particles. [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter). Those mechanisms make it necessary to specify whether cancellation prevents births, removes residue, or both.

## Make birth ownership explicit

A presentation system may receive an animation marker, a replicated combat event, and a local prediction for the same attack. If all three independently spawn the impact, the result can be doubled brightness, extra sound, and an inflated particle count. Choose the owner for each layer and define how duplicate notifications are recognized. A cast identifier plus a phase identifier can support deduplication, but the actual identifier and authority scheme must match the current game's architecture.

Separate predicted preparation from confirmed consequence when the gameplay contract requires it. A hand charge may be harmless to show locally before the hit is confirmed, while a victim-centered explosion can falsely promise a successful hit. The effect design must distinguish those meanings. Do not let a local marker silently apply damage, knockdown, anchoring, or target movement. Preserve the G-only control-denial rule.

For delayed births, check the cast's validity again when the delay expires. Scheduling a callback while the attack is active does not guarantee that the attack still exists later. A cancellation token or generation comparison should prevent a delayed burst from reviving a retired effect. Returning an object to a pool must invalidate earlier callbacks before it can be reused for another cast.

## Cancellation is a policy, not one universal command

Define a soft stop for normal completion: no new births, existing residue fades, attachments stop following when appropriate, and the object retires after its visible responsibility ends. Define a hard stop for invalid context: remove specified visuals immediately, stop update connections, release ownership, and prevent future callbacks. Some layers can drain while others must vanish. A beam attached to a deleted target should not survive merely because smoke is allowed to fade.

Do not use a global runtime shutdown to cancel one cast unless the API explicitly defines that behavior and the application intends to stop every effect. A global deinitialization can break unrelated actors and later re-entry. Likewise, destroying a carrier before its intended world-space residue completes may remove more than the art brief expects. Test the actual parent/child lifetime behavior.

## Define the replay guarantee precisely

There are several possible guarantees: the same semantic events occur; the same number of requested births occurs; the same custom trajectories are computed; or identical pixels are rendered. These are progressively stronger claims. A seeded application scheduler does not by itself control engine-internal randomness or rendering. Do not advertise pixel-identical native particle replay without evidence.

For diagnostics, preserve the event log, cast identity, chosen parameters, source trajectory, and quality tier. This can make a lifecycle bug reproducible even when individual decorative particles differ. For a late observer, specify whether to reconstruct the current phase, show a reduced catch-up accent, or skip an already-finished event. Replaying every missed birth at once can create a visually false burst and a workload spike.

The engine test matrix should include cancellation before release, cancellation during residue, source deletion, target deletion, repeated activation, immediate pool reuse, and a late duplicate event. These are proposed tests. An offline mathematical fixture can validate a scheduling model but cannot certify Roblox rendering, replication, texture readiness, or event delivery.

Claude prompt: "Name each layer's birth owner, cancellation policy and retirement condition. Prove that stale callbacks cannot affect reused objects. State the exact replay guarantee and what randomness it excludes. Separate presentation events from combat authority, and report offline model checks separately from in-engine lifecycle tests."

No live effect controller or network behavior was changed in this research pass.

Related: [Engine and lifecycle index](INDEX.md) · [Trail reuse](03%20Trails%20preserve%20history%20until%20the%20lifecycle%20clears%20it.md) · [Flipbook phase](04%20Flipbook%20lifetime%20and%20texture%20sampling%20change%20the%20performance.md) · [Forge runtime contract](07%20Verify%20Forge%20editor%20runtime%20and%20export%20as%20separate%20contracts.md)
