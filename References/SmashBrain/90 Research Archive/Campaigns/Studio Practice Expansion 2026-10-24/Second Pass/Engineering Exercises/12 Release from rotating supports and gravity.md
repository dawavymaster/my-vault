---
title: "Release from rotating supports and gravity"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "physics"]
status: research-study
implementation_tested: false
---

# Release from rotating supports and gravity

## Production failure

A character releases a held prop while standing on a rotating platform. The prop inherits only the platform center's linear velocity and appears to jerk sideways relative to the hand. A second implementation adds the platform velocity twice because the held object already inherited part of it. A third advances custom gravity with render time while collision uses simulation time, producing different trajectories under frame drops.

This exercise separates coordinate frames, velocity composition, and integration ownership. It applies to authored cinematic props and permitted ability objects. It does not replace BZ1 movement, alter flying characters, change world gravity, or introduce new control effects.

## Source evidence

[BasePart:GetVelocityAtPosition](https://create.roblox.com/docs/reference/engine/classes/BasePart) returns assembly velocity at a world-space point, accounting for the difference between points on a rotating assembly. [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService) documents that simulation timing is distinct from render timing. The release composition and test design below are original adaptation.

## Original SMASH adaptation

Write down the frame for every vector before composing it. A hand-relative throw direction must be transformed into world orientation. A world-space support velocity must not be transformed again as though it were local. A support-relative position needs the support's actual transform at the release sample. Position, direction, and velocity have different transformation rules.

For a rigid support, the standard relationship is point velocity equals center velocity plus angular velocity crossed with the offset from the rotation center. Prefer the engine's appropriate point-velocity query where its contract matches the object, then verify the resulting sample. Do not substitute a nearby object's AssemblyLinearVelocity without checking whether it describes the relevant assembly and point.

Choose exactly one motion owner after release. Either the engine simulates the released assembly under its intended forces, or an explicitly authored kinematic path owns placement and collision. A hybrid that sets positions every render frame while also applying physics impulses can produce jitter that no animation smoothing will cure.

## Concrete release exercise

Use a simple rotating support with a marked center, a marked release point, and a prop held at that point. Sample support orientation, point velocity, hand pose, and prop state at the same declared simulation boundary. Release with zero relative throw first. Expected behavior is continuity with the support point's instantaneous velocity, followed by the declared forces, without an artificial sideways jump.

Then add a known local throw velocity. Convert it once into world space and combine it with the intentionally inherited support contribution. Record whether the prop already possessed that contribution before release. This prevents double inheritance. Repeat with stationary support, pure translation, pure rotation, and translation plus rotation; the stationary case serves as a useful negative control.

For a custom ballistic diagnostic, use a fixed initial state and compare the sampled trajectory against the analytic constant-acceleration path. If the actual game relies on engine physics, this diagnostic is a reference expectation, not a replacement solver. Contacts, constraints, drag, or changing acceleration invalidate a simple free-flight comparison and must be labeled separately.

## Time-step reasoning

Illustrative, untested semi-implicit integration:

```lua
velocity += acceleration * dt
position += velocity * dt
```

This update has numerical error and is not an engine-equivalent physics simulation. Compare it over equal elapsed time using different step partitions, including one unusually long step. Decide whether the resulting error fits the visual and collision tolerance. If substeps are required, bound their cost and preserve the remainder rather than silently dropping time.

Do not use an arbitrary fixed display-frame increment because a clip was authored at thirty frames per second. Clip sampling, rendering, and physical integration can have different rates. Synchronize the release event through the accepted action timeline, then let the chosen motion owner advance it under its own explicit clock.

## Failure signatures and acceptance

An error that increases with distance from the platform center suggests missing angular contribution. An error proportional to support speed suggests double or absent inheritance. A trajectory that changes with rendering performance suggests a clock or integration mismatch. These are diagnostic hypotheses, not proof; confirm them with the controlled variants.

A pass shows continuous release pose, correct frame conversion, one motion owner, and an error envelope measured across the chosen step range. Inspect the animation as well: the hand should open and the body should follow through in a directed way, rather than relying on correct physics to make an abrupt pose convincing.

## Claude task prompt

“Draw the coordinate frames and name every velocity contribution at release. Build stationary, translating, and rotating-support fixtures. Demonstrate that inheritance occurs once, compare integration across step partitions, and show the release pose at normal speed. Preserve current locomotion and gravity configuration; report the exact limits of the isolated test.”

Related: [Projectile coverage](11%20Projectile%20sweeps%20at%20initial%20overlap%20and%20rotation.md) · [Metamorphic tests](17%20Metamorphic%20ability%20tests%20and%20counterexamples.md) · [Index](INDEX.md).
