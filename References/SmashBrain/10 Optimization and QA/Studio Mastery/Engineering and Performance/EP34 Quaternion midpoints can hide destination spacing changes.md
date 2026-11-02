---
title: "EP34 Quaternion midpoints can hide destination spacing changes"
date: 2026-10-25
tags: [smashbrain, engineering, animation, blender, interpolation]
review_state: original-study-with-isolated-blender-probe
---

# EP34 Quaternion midpoints can hide destination spacing changes

## Follow-up to a real failed expectation

The first complete interchange fixture exposed approximately 0.01823 scene units of arm geometry disagreement at quarter frames despite near-perfect integer and midpoint agreement. A separate read-only background Blender probe then opened the saved source and destination fixture scenes. It did not save or change either file. The [probe receipt](Records/session004-rotation-probe.json) records source hashes, exact sampled local rotations and three executed assertions.

The source shoulder uses XYZ Euler rotation, moving on a single axis from -0.3 to 1.1 radians between source frames 24 and 25. The imported shoulder uses quaternion rotation. At source 24.25, the source angle is approximately 0.0500000 radians, while the declared destination sample is approximately 0.0389456. At 24.5, both are approximately 0.4000000. At 24.75, the source is 0.7500000 while the destination is approximately 0.7610545. Correct endpoints and a correct midpoint therefore conceal changed spacing on both sides of the midpoint.

## Narrow primary-source anchor

The [glTF interpolation specification](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc#interpolation-slerp) describes spherical interpolation for LINEAR rotation channels and allows implementations to approximate it for application-specific targets. The installed importer creates quaternion component curves and maps LINEAR to linear Blender key interpolation. These selected function bodies were read; their installed hashes are in the session source ledger. This study does not label every approximation a specification violation.

The probe computes sign-aware quaternion distances against two explicit controls. Source samples agree with the same-axis spherical interpolation control within approximately 6.7e-8 in component distance. Destination samples agree with normalized component interpolation within approximately 6.0e-8. At the quarter samples, source-to-destination quaternion component distance is approximately 0.005527; at the midpoint it is approximately 3.1e-9. Those distances are not degrees, world units or a perceptual quality score.

A separate [binary-channel inspection](Records/session004-glb-channel-probe.json) decoded the actual GLB shoulder channel instead of assuming the exported endpoint values. Its four assertions passed: the channel is LINEAR with the declared bracketing times, the encoded endpoints match the known single-axis source, the spherical control matches the observed source samples, and normalized component interpolation matches the observed destination samples. This separates preserved encoded endpoints from the destination’s sampled spacing. It remains a bounded standard-library calculation for this known file, not a general glTF player.

## Original production interpretation

This small experiment narrows the earlier unexplained subframe discrepancy to an observed local rotation behavior in one single-axis segment. It does not prove an equivalent result for arbitrary multi-axis Euler motion, long rotations or different importers. The source’s path and timing matter separately: two methods can trace the same rotational route with a different speed profile. A quick visual check of the biggest poses can miss that difference.

For anime-style R6 action, spacing communicates weight. An acceleration into contact and a restrained recovery are artistic decisions. If a transfer changes that spacing, asking Claude to improve the source anticipation may solve the wrong problem. First compare source and destination timing near the troublesome interval. Keep the authored performance available so a transfer correction does not get mixed with an animation redesign.

This is also why changing every curve to a single interpolation mode is a poor default. A source artist may use an intentional hold, abrupt accent or controlled ease. A destination representation may expose different interpolation controls. The task is to preserve the intended observable motion within an agreed tolerance, not to make the editor labels match. Conversely, label differences alone do not prove visible damage; the comparison must show the consequence.

## Useful acceptance design

Choose quarter samples as well as endpoints and midpoint for a fast rotational interval. Include an asymmetric part or landmark whose motion reveals the orientation. Keep all angles, component distances and world-space errors labeled distinctly. In this fixture the arm geometry metric and the local rotation probe provide complementary evidence; neither should be renamed as the other.

Use the dense-timebase result as a controlled mitigation experiment. It reduces the declared sample discrepancies in this fixture without changing the intended two-second duration. It does not establish the minimum adequate bake rate or prove that a large production clip should use the same settings. Compare export size, destination editability and normal-speed motion before selecting a production route.

A meaningful regression test should fail if only endpoints and midpoint are checked. Retain the known quarter-sample difference as a negative control, then require a candidate correction to reduce the relevant error while preserving origin, duration and source intent. Do not modify the installed importer automatically. A route-specific correction belongs in a reviewed duplicate and a fresh receipt.

## Claude task prompt

When an imported action feels oddly timed, separate pose design from transfer interpolation. Read the relevant source and destination representation, sample local rotation and visible geometry around the interval, and compare more than its endpoints and midpoint. Preserve quaternion sign equivalence in numeric checks. Explain measured spacing changes using the actual fixture, avoid universal claims about Euler or quaternion quality, and leave approved gameplay and locomotion unchanged while testing a correction.

Related: [Subframe accent witness](EP31%20Integer%20frame%20agreement%20misses%20subframe%20accents.md), [Per-joint crossfade diagnosis](EP28%20Crossfade%20diagnosis%20without%20flattening%20the%20action.md), [Interchange evidence guide](Tools/Blender%20interchange%20guide.md), [Batch index](INDEX.md).
