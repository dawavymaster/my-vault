---
title: "EP47 Bounded catch-up with explicit time debt and replay effects"
date: 2026-10-25
tags: [smashbrain, engineering, performance, session006]
review_state: primary-source-synthesis-with-bounded-offline-models
---

# EP47 Bounded catch-up with explicit time debt and replay effects

## Primary timing boundary

RunService.PreSimulation and PostSimulation describe a simulation delta that can differ from actual time between frames. The current BindToSimulation documentation requires Workspace.UseFixedSimulation and describes callbacks during client resimulation, with synchronized-access restrictions. These are explicit preconditions, not evidence that this game has enabled the model. [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService).

## Original problem to isolate

A custom effect or gameplay subsystem accumulates elapsed time and performs fixed-size updates. After a long frame, it runs many updates at once. The extra work can extend the next frame, which produces more accumulated work. A developer caps the input delta to make the spike disappear. The graph improves, but part of the elapsed time is silently erased, potentially delaying an expiry, slowing a projectile or shifting the moment an opponent can act.

Choose the time policy explicitly. A subsystem can retain debt and catch up under a work cap, discard time under a documented presentation rule, jump to an analytically evaluated current state, or stop an obsolete effect. Those choices are not equivalent. An authoritative ability timer and a decorative drifting particle should not automatically share the same overload policy merely because both update every frame.

The new witness uses a fixed step and a maximum number of callbacks per advance. Unprocessed time remains debt. It records total received time, processed time, remaining debt and explicit discarded time. The accounting invariant is received equals processed plus debt plus discarded, within numerical tolerance. This does not demand that every subsystem simulate every old cosmetic frame; it demands that any omission be named and attributable.

## Actual synthetic outcome

With a step of 0.01 seconds, maximum four steps and an elapsed input of 0.25 seconds, the model performs four callbacks and retains 0.21 seconds. Six zero-elapsed advances can drain that debt with callback counts four, four, four, four, four and one. A separate test explicitly discards the debt and still balances the ledger. A naive clamp to 0.04 seconds would have erased the other 0.21 seconds without a record.

The fixture also rejects negative or nonfinite elapsed input and unreasonable values outside its declared domain before changing its ledger. The model is bounded to avoid presenting floating-point overflow as a scheduling result. It does not step Roblox physics, impose an engine frequency or measure a device. Its callback counts are evidence about the original accumulator only.

## Quality-preserving alternatives

For a purely cosmetic fade, evaluating opacity from a trusted activation start time can be better than replaying every missed incremental subtraction. For a collision-bearing trajectory, jumping directly to the endpoint can miss an encounter; combine the chosen time policy with a declared swept-contact approximation and an authoritative state check. For an expired impact flash, catching up historical emission can be worse than discarding it because it shows a hit that is no longer occurring.

Retained debt also has a cost. If the arrival rate permanently exceeds processing capacity, bounded work per callback alone does not stabilize the system. Record debt age and growth, then choose a separate overload action. Do not celebrate a low callback duration while the visual state falls seconds behind. Acceptance includes bounded latency to the useful phase, not merely bounded iteration count.

## Replay and presentation side effects

The documented resimulation behavior creates another distinction: pure state update versus one-time visible side effect. If a simulated step can be replayed, blindly emitting a burst or playing a sound on every invocation can duplicate presentation. A future implementation needs a defined event identity and reconciliation policy. Store simulation output separately from presentation consumption, and ensure a rollback can correct pending presentation without reopening an obsolete activation.

Do not retrofit the fixed-simulation API into the live project solely because the documentation exists. Establish current availability, synchronization rules and controller compatibility in an isolated pilot. The preserved BZ1 movement and flying controls are not a convenient test bed for an unreviewed architecture migration. Existing authoring timing should remain the reference for the new capture.

## Acceptance and Claude task prompt

Choose one overloaded subsystem and identify its actual clock source, authority role and useful lifetime. Build a trace with an ordinary frame, a large gap, repeated overload and interruption. Report received, processed, debt and discarded time alongside phase correctness. Compare bounded catch-up, analytic evaluation and explicit expiry without inventing engine guarantees. If using a replay-capable API, show that repeated simulation does not duplicate sound, VFX or damage. Keep measured callback work separate from displayed frame pacing and do not claim a speedup until the actual target environment has been profiled.

Related: [EP21 Frame statistics that cannot hide the contact hitch](EP21%20Frame%20statistics%20that%20cannot%20hide%20the%20contact%20hitch.md), [EP24 Late assets must not replay missed impacts](EP24%20Late%20assets%20must%20not%20replay%20missed%20impacts.md), [EP44 Swept contacts and the initial overlap blind spot](EP44%20Swept%20contacts%20and%20the%20initial%20overlap%20blind%20spot.md), [Delivery and contact witness guide](Tools/Delivery%20and%20contact%20witness%20guide.md), [INDEX](INDEX.md)
