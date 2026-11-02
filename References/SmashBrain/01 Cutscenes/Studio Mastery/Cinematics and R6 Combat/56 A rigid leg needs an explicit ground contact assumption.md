---
title: "A rigid leg needs an explicit ground contact assumption"
date: 2026-10-25
tags: [smash-universe, cinematics, r6-animation, source-study, offline-experiment]
---

# A rigid leg needs an explicit ground contact assumption

## What was actually tested offline

An isolated mathematical experiment represented a leg as a rigid two-dimensional box, two study units tall and one deep. Five static rotations, from zero to sixty degrees, compared locking the underside center to ground with translating the lowest corner to ground. At every nonzero tested angle, center locking left a corner below the plane. Corner locking removed penetration in these cases but produced edge contact, not a flat sole. The diagram was inspected after generation.

This is not an imported R6 rig, a Motor6D test, a physics simulation or a continuous animation. The dimensions are study assumptions, not measurements of the live character. Its narrow result is useful because it exposes a mistaken contact assumption that can survive an otherwise tidy pose calculation.

## A planted point is not a planted surface

When Claude is told to keep a foot planted, it must identify what is being held: a marker, a corner, an edge or the whole underside. Those constraints are not interchangeable. A single point can remain at ground height while another part of the same rigid geometry penetrates the floor.

The source experiment shows that distinction without a camera hiding it. At thirty degrees, the center-lock case reaches a minimum height of minus 0.25 study units. At sixty degrees it reaches approximately minus 0.4330. Those numbers belong only to this box and rotation convention; they are not recommended tolerances for the game.

For a real authored pose, inspect the actual geometry and all relevant contact points. A leg's visual underside may not coincide with a convenient rig pivot. Costume additions, scaling and a sloped surface can change the required clearance. Reusing a generic marker without checking those facts can produce sliding or penetration that looks like poor animation even when the keys themselves are smooth.

## Choose the intended support state

A flat plant, an edge pivot, a traveling step and an airborne leg need different review criteria. Mark the support state over the authored timeline. If the pose intentionally rolls onto an edge, the root and torso should make that choice believable. If the intended state is flat, rotating the rigid leg through a large angle may be the wrong design.

R6 does not provide an articulated ankle to preserve a flat foot while independently leaning the lower leg. Preserve the rigid body contract. Consider a different torso angle, root route or action amplitude instead of inventing anatomy or scaling the limb to conceal the mismatch.

Do not automatically solve every clearance problem by lifting the entire character. That can remove penetration while creating floating, changing the intended contact height or breaking a paired interaction. A geometric clearance fix is only one part of the performance.

## Transfer the test into a useful authoring review

For a proposed kick, choose loaded stance, maximum extension and recovered stance. Record the support state and inspect the actual underside geometry from a diagnostic camera. Then examine the intervals between those poses in a continuous export. Static passes cannot prove that interpolation remains clear of the floor or that the support point changes smoothly.

If the defect appears only between keys, inspect the path rather than adding more random keys. If a selected contact corner changes, check the transition explicitly; choosing whichever point is lowest independently at every frame can introduce a discontinuity. If the root must move, verify the partner contact and final camera again.

## A contact selector can create a discontinuous correction

A second isolated sweep evaluated sixty-one angles from minus fifteen to plus fifteen degrees in half-degree steps. It selected the lowest corner at each angle and forced that corner to the same world point. At the change from minus 0.5 to zero degrees, the selected corner switched and the required horizontal hip position jumped approximately 0.9825 study units. There is no time axis in this test, so this is an adjacent-sample displacement, not a measured velocity or game frame defect.

A comparison that preserved the horizontal underside-center anchor while separately resolving vertical clearance avoided that particular selector jump. Its largest adjacent horizontal change was approximately 0.01745 units. However, its contact edge migrates; it is not a complete planted-foot solution. The comparison isolates the assumption responsible for one discontinuity rather than proving a universally correct solver.

For authoring, keep contact ownership explicit during a plant and design the transition when support changes. Do not independently choose a new attachment point at every sample and then smooth the resulting root motion without understanding the switch. Smoothing can hide a sudden correction while introducing a slide. In the actual rigid R6 geometry, the appropriate repair may be a different pose or support transition. This experiment does not establish that the existing game uses this flawed algorithm.

## Honest acceptance and remaining work

The offline assertions passed: all five corner-lock examples had zero minimum height within numerical tolerance, and all four nonzero center-lock examples penetrated the ground. These are geometric results only. No balance, weight, gravity, appeal, exported animation or runtime behavior was tested.

The next meaningful step is an isolated authored R6 interval using the actual approved rig and a declared support state, followed by diagnostic and intended-camera exports. Preserve approved locomotion, current combat behavior and Eclipse/Forge responsibilities. This experiment should improve the question Claude asks about a planted foot; it must not be presented as proof that the game's footwork has been repaired.

## Sources and local evidence

- [Original rigid-box support-contact experiment](Records/session006-support-lab.json) — Executed isolated static mathematical experiment and inspected original diagram; not a live R6 rig or animation.
- [Inspected visual evidence](Media/session006-rigid-leg-support-proxy.png)
- [Contact-selector sweep and numeric assertions](Records/session006-contact-switch-lab.json)
- [Inspected contact-selector diagram](Media/session006-contact-switch-proxy.png)

Related:

- [Foot contacts and landing receivers for rigid R6](05%20Foot%20contacts%20and%20landing%20receivers%20for%20rigid%20R6.md)
- [Translate flexible reference poses into rigid R6](29%20Translate%20flexible%20reference%20poses%20into%20rigid%20R6.md)
- [Diagnose foot sliding in the correct reference frame](34%20Diagnose%20foot%20sliding%20in%20the%20correct%20reference%20frame.md)
- [Marisa separates reach support and impact framing](44%20Marisa%20separates%20reach%20support%20and%20impact%20framing.md)
- [Manon paired throws require one shared spatial plan](45%20Manon%20paired%20throws%20require%20one%20shared%20spatial%20plan.md)
- [Lane index](INDEX.md)
