---
title: Compose procedural motion without accumulating stale poses
date: 2026-10-17
tags: [animation, r6, procedural-motion, scheduling]
status: researched-production-guidance
implementation: false
---

# Compose procedural motion without accumulating stale poses

## Evidence and the question

Why can a small procedural head turn become a growing twist, even when its requested angle is constant? The missing contract is often whether the value being modified is a fresh authored pose or yesterday’s already modified result. This note proposes an ownership protocol; no callbacks or live rigs were changed.

TheGamer101’s August 3, 2017 [Transform announcement](https://devforum.roblox.com/t/new-property-motor6dtransform/46813) introduced composing scripted motion with animation and used `Stepped` in its historical example. Current [Motor6D.Transform documentation](https://create.roblox.com/docs/reference/engine/classes/Motor6D/Transform) places typical Animator writes after PreAnimation and before PreSimulation, with a deferred joint update after PreSimulation. Current [RunService documentation](https://create.roblox.com/docs/reference/engine/classes/RunService) identifies PreSimulation as the replacement for Stepped. Those are scheduling facts, not evidence that arbitrary competing writers become safe in that phase.

The current [Animator.EvaluationThrottled contract](https://create.roblox.com/docs/reference/engine/classes/Animator) says evaluation can reuse the prior pose. Homeomorph’s May 27, 2026 [procedural migration recommendation](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414) checks that condition before layering a local Transform offset. Its example is not permission to assume every unanimated R6 joint receives a fresh reset.

## Specify the composition owner

Proposed design: one component owns final procedural composition for a given joint on a given client. Other systems submit intentions, not joint writes. An aim controller submits a desired direction; a recoil controller submits a transient rotational offset; a breathing layer submits a small authored signal. The composition owner decides which requests apply, their coordinate spaces, their ordering, and their lifetime. This can be simple; the important property is explicit ownership.

Each request needs a semantic frame. An offset around a character-local axis differs from an offset around the joint’s animated local axis. Multiplying transforms in the opposite order changes the result. Specify the intended behavior with an asymmetric test pose: tilt the torso, turn the head, and aim diagonally. A neutral frontal pose can make two incorrect orders look equally plausible. Do not choose multiplication order from the visual appearance of an identity pose.

Keep a distinction between authored base, procedural contribution, and previously submitted final value. If a joint is not animated this frame, the system needs a deliberate base policy. It could use a controlled rest transform or a retained authored sample, depending on the rig and behavior. It must not silently treat its own last output as a fresh base. Skipping work when animation evaluation is throttled is one protection, but an unkeyed or externally written joint still requires investigation.

## Build a diagnostic trace

For an isolated test, record the animation state, whether evaluation was throttled, the requested procedural angle, and the value read before composition. Also record whether another system wrote the joint after the compositor. The trace should allow a reviewer to answer: “Did the request grow, did the base drift, or did a later owner overwrite the result?” These are different bugs with different remedies.

Use a constant request first. Hold the desired look direction unchanged while the authored pose remains steady. A cumulative rotation indicates a base or ordering problem, not noisy player input. Then animate the torso under the same request. Finally move the target smoothly across the body. Only after those cases pass should noise, spring response, camera effects, and weapon sway enter the specimen.

Test a skipped-evaluation interval deliberately in a controlled harness if available, while clearly labeling how it was induced. A distant character, a throttled evaluation, and a low render rate are not interchangeable conditions. Record the actual diagnostic signal instead of inferring it from perceived choppiness. If the property cannot be observed in the available environment, list that case as untested rather than manufacturing a result.

## Separate timing from presentation

An anime attack can intentionally contain a held pose and a sharp release. The procedural layer should respect that authored rhythm. Do not globally smooth the whole character to hide a compositor fault. Decide whether aiming continues during anticipation, becomes restrained during the strike, and returns during recovery. These are creative decisions encoded as contribution weights, not accidental consequences of callback timing.

A camera-relative aim request should also define what happens when the camera cuts. The desired angle may jump without the character having made a physical turn. A cutscene can use a separate cinematic aim target, while ordinary gameplay retains its own aiming policy. Avoid sharing one mutable target between unrelated camera and character systems. The handover must have a named owner and an explicit release condition.

There is no universal smoothing constant in this protocol. Select candidate response times against the actual animation and view, then compare lag, overshoot, and silhouette. If smoothing delays the forearm effect anchor past the visible strike, repairing the effect with an earlier spawn time merely hides the upstream mismatch. Fix the ownership and timing first.

## Claude production directive and acceptance

Claude should produce a frame-ownership diagram before implementing procedural overlays. The diagram must name the base source, the final writer, the update phase, the coordinate space of each offset, and the cancellation path. Negative prompt: do not repeatedly multiply into an unknown prior Transform; do not patch every twitch with random interpolation; do not move rest attachments each frame to imitate an animation channel.

Acceptance requires bounded pose behavior under a constant request, stable restoration when a contribution ends, and no residual offset after character replacement. Compare a clip with the procedural layer disabled and enabled using the same source version. Record any remaining frame-dependent difference. The protocol must preserve approved locomotion and cannot use anchoring or other non-G control denial as a stabilization trick. A completed implementation would still need actual local and remote playback review; this document supplies the test design only.

## Related

- [Joint contract audit](01%20Audit%20the%20actual%20R6%20joint%20contract%20before%20migration.md)
- [Per-joint blending](04%20Design%20a%20per-joint%20blend%20matrix%20for%20combat.md)
- [Three-observer replication](03%20Prove%20animation%20replication%20with%20three%20observers.md)
- [Earlier owner diagnosis](../../R6%20Production/Mechanics/03%20Diagnose%20twitching%20by%20separating%20animation%20owners.md)
- [Preserve deliberate snap](../../Development%20Studies/Animation%20and%20rigging/Preserving%20snap%20when%20smoothing%20noisy%20motion.md)
- [Animation quality workflow](../../Production%20Guides/Animation%20quality%20workflow.md)
