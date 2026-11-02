---
title: Military trailer - trajectory geography and nonmesh smoke
date: 2026-10-26
tags: [cutscenes, direction, reference-study, original-production-guidance]
evidence: sampled-frames
implementation_tested: false
---

# Military trailer - trajectory geography and nonmesh smoke

## Source and observed progression

[Fotograma's Military Tower Defense trailer](https://www.youtube.com/watch?v=5pVw5eUD3r0) is credited by its producer as work for Simple Games. The [studio portfolio](https://fotograma.ca/) identifies the project as an animated trailer and describes a workflow spanning preproduction, animation/capture, compositing and editing. That is producer evidence, not proof that every frame renders inside Roblox. The downloaded source is 2560 by 1440 at 24 frames per second; the studio's marketing resolution label is not a substitute for the actual file metadata.

Twelve overview frames and sixteen targeted frames were inspected. In the detail set, 22.0–22.833 show mostly pale sky. A burning descending object enters at 23.083; its orange flame and darker trail become clear by 23.625. At 23.875 the view establishes buildings and an intersection from above. From 24.167 the trail crosses that recognizable layout. A luminous bloom is visible near the intersection by 24.667, and a larger fire/smoke mass develops through 25.5. The next samples show armed figures at street level. These samples bracket an approach and consequence; they do not recover an exact collision frame or continuous acceleration curve.

## Original direction lesson

The useful structure is an ordered explanation: direction, destination, consequence, witnesses. Sky gives the moving form a simple background. The aerial view then gives that trajectory a place in the world. Ground-level figures restore human scale. Do not copy only the explosion while omitting the setup that makes the explosion understandable.

For SMASH, choose one target point that exists before the camera changes. Keep a small spatial ledger containing the source origin, destination, camera side of the action, and the point of interest in each shot. If a camera cut makes a projectile appear to reverse direction, either redesign the angle or insert a neutral orientation shot. A viewer should be able to point toward the destination before the impact begins.

The source's implementation is unknown. The following nonmesh reconstruction is an original proposal, not a reverse-engineering claim. Split the effect into a moving leading accent, a narrow trajectory trace, trailing smoke and a short impact expansion. Use attachments and a Beam or Trail for the readable path, ParticleEmitters for smoke and sparks, and an authored flipbook for a compact changing burst. Do not turn every layer into a large translucent sphere. The layers need different spatial jobs and different decay patterns.

World-space smoke should record where the moving origin has been rather than behave like an unchanged object glued to its nose. For a proposed distance-based emission controller, emit only when travel exceeds the chosen spacing, cap catch-up emission after a stall, and reset history on teleport. These are design requirements for a future implementation. They are not claims that an untested script is stable or that this trailer uses that method.

## Timing, volume and performance exercise

Make three separate passes. First, a path-only pass shows origin, destination and camera continuity. Second, a body-and-environment pass checks whether the viewer can still identify scale and consequence. Third, add nonmesh smoke and light. A bright burst should not arrive before the motion establishes its destination unless the scene deliberately withholds the event and explains it afterward.

Build the smoke silhouette from a small number of coherent size bands. Too many equally bright particles make a granular ribbon rather than a volume. Overlapping transparent layers may become expensive even when no meshes are used. Measure the cost at the intended camera distance, with multiple concurrent effects, on representative devices. Record actual frame time and visible coverage; particle count alone is not a complete budget. Low quality should retain the direction cue and contact marker before decorative embers.

Exaggeration should clarify the trajectory and impact radius without changing the gameplay hit area. A cosmetic smoke plume can be broad, but its shape must not falsely promise damage across the whole screen. During a gameplay-connected scene, the server's existing combat rules remain authoritative. The reference does not authorize longer stuns, extra knockdowns or new persistent map content.

## Failure checks and Claude brief

Check a camera placed behind the projectile, beside it, and near the receiving point. A single ribbon that looks volumetric from one view may collapse from another. Inspect the leading accent against pale sky and dark streets. Stop the effect halfway through and verify that attached objects, emitters and temporary lights are cleaned up. Simulate low frame rate before approving a distance-emission proposal. None of those runtime checks occurred in this research session.

Claude brief: Use the inspected source to explain trajectory and scale. Author an isolated nonmesh prototype with one origin, one destination and separate travel, smoke and impact phases. Supply body-only and effects-on captures, a low-quality variant, measured device results and cancellation evidence. Keep the distinction between observed appearance and proposed implementation explicit. Do not claim the source's particle settings or rendering engine were recovered from screenshots.

[Local source](../Media/Creator%20Showcases%202026-10-26/5pVw5eUD3r0.mp4) · [Targeted samples](../Study%20Frames/Session016/5pVw5eUD3r0-detail.jpg) · [VFX subject index](../../03%20VFX/INDEX.md) · [Ensemble effect hierarchy](13%20Anime%20Frontlines%20-%20direct%20the%20ensemble%20and%20effect%20hierarchy.md).
