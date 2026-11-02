---
title: "EP58 Render-step dependencies need explicit order and bounded work"
date: 2026-10-25
tags: [smashbrain, engineering, scheduler, session008]
review_state: primary-source-synthesis-with-isolated-witness
---

# EP58 Render-step dependencies need explicit order and bounded work
## Primary scheduling boundary

BindToRenderStep is client-side, orders callbacks by integer priority and does not guarantee a stable order between equal-priority bindings. Rendering waits for render-step work to finish. Roblox's task-scheduler guidance recommends reserving this phase for work that must occur between input and rendering, such as camera movement. [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService#BindToRenderStep), [Task scheduler](https://create.roblox.com/docs/performance-optimization/microprofiler/task-scheduler).

## Original failure case

A camera director, recoil layer and screen-space effect each bind independently. All use the same priority because each author copied a working sample. In one run the overlay reads the final camera; in another it reads the pre-recoil camera. The effect appears to shimmer or lag despite stable animation keys. Moving every function to an earlier priority hides one case and breaks another.

Describe dependencies before choosing numbers. For a particular existing pipeline, input interpretation might feed a desired camera pose, then a director composes framing, then a permitted shake layer modifies presentation, then a projection-dependent cue reads the result. That ordering is an example to inspect, not a universal sequence for every game. A camera override can legitimately suppress or absorb a separate shake layer.

## Read ownership and write ownership

For each callback, list the state it reads and writes, the required phase, and its reason for running every render step. A projection calculation that reads the camera has a dependency even if it writes no camera property. A background catalog scan has no such dependency and should not occupy the render-critical path merely because a convenient loop exists there.

Keep the approved R6 motion owners intact. Render order is not permission to add a second Motor6D writer or to rewrite the BZ1 locomotion layer. If visible twitch comes from competing pose authors, an arbitrary priority change can make the fight deterministic while leaving the underlying ownership defect. Resolve the intended owner and destination phase first.

## Binding identity is a resource lifetime

A cleanup call unbinds by name. If activations reuse one global binding name without a coordinating owner, a late cleanup can target a newer binding. Give the current registry enough information to distinguish generations, or use unique owned names under a deliberate naming policy. Names should be stable enough for diagnosis and bounded enough to avoid endless registrations.

The offline camera and pooled-lease tests demonstrate the general stale-owner problem, but they do not call BindToRenderStep. A later isolated Studio test should count actual active bindings through the project's own instrumentation, not infer them from the number of objects still visible. A destroyed visual does not prove that its separate frame callback was removed.

## Separate a dependency fix from an optimization

Record a baseline with callback names, order, owner identities and relevant visible state. Then change only the ownership or ordering defect. If optional expensive work also needs relocation, measure that as a separate candidate. Otherwise a frame-time improvement can conceal a new one-frame visual lag, and a smoother camera can obscure unchanged CPU cost.

Use render-step delta as elapsed callback cadence, not as the duration of the callback itself. Measure the relevant code region with a suitable local clock or profiler label. Keep the capture device, visual load, camera route and concurrent effects comparable. No render cost or improvement was measured in this session.

## Failure signatures and acceptance

A dependency defect often changes when two layers are enabled together, when a shot is skipped, or when cleanup arrives late. A cost defect grows with work performed in the callback and can stall rendering regardless of correct order. They can coexist, so preserve separate evidence for both.

Acceptance requires explicit order where needed, no stale unbinding, no unrelated work added to the critical path, and stable final framing across interruption. Validate visual continuity at intended speed as well as the callback trace. A numerically ordered list alone cannot show that the chosen order looks right.

## Claude task prompt

Inspect the actual render callbacks for one cinematic. Produce a dependency table with reads, writes, owner, phase and binding lifetime. Identify equal-priority dependencies and work that does not need the render-critical phase. Propose the smallest correction, with a controlled overlap/skip test and separate timing capture. Do not change approved locomotion or claim a performance gain from callback rearrangement alone.

Related: [EP57 Temporary camera ownership must survive interrupted handoffs](EP57%20Temporary%20camera%20ownership%20must%20survive%20interrupted%20handoffs.md), [EP59 Deferred callbacks can survive visual destruction](EP59%20Deferred%20callbacks%20can%20survive%20visual%20destruction.md), [EP61 Nested profiler spans are not additive frame costs](EP61%20Nested%20profiler%20spans%20are%20not%20additive%20frame%20costs.md), [Lifecycle and span witness guide](Tools/Lifecycle%20and%20span%20witness%20guide.md), [INDEX](INDEX.md)
