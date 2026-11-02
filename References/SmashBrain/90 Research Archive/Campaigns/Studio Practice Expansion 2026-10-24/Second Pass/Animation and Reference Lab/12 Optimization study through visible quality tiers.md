---
title: "12 Optimization study through visible quality tiers"
tags: [smash-universe, research, animation, studio-practice, second-pass]
date: 2026-10-24
---

# 12 Optimization study through visible quality tiers

Related: [Lab index](INDEX.md) | [11 Anime background study for shot-specific model accuracy](11%20Anime%20background%20study%20for%20shot-specific%20model%20accuracy.md) | [13 Behaviour studio integration and tool adoption gates](13%20Behaviour%20studio%20integration%20and%20tool%20adoption%20gates.md) | [15 Non-mesh force cues across cutscene camera changes](15%20Non-mesh%20force%20cues%20across%20cutscene%20camera%20changes.md)

## Primary reference and inspected evidence

[David Deckert, Blender Conference 2025](https://video.blender.org/videos/watch/760e6dcb-4ea2-49ba-9107-d0e30eb3ee50). The official description places this work in a Blender, glTF, and BabylonJS workflow. Eight sampled frames show a quality comparison, a forest lighting scene, ambient-occlusion options, an export interface, geometry detail, and compression discussion. This is not a Roblox benchmark. The samples and description support investigating quality tiers and delivery cost; they do not establish the presenter's full performance results. Audio and continuous viewing remain unreviewed.

## Original SMASH quality-tier exercise

Choose one representative combat scene containing two fighters, a dense background, a close camera, and several overlapping effects. Define what the player must still perceive at the lowest supported quality: opponent position, attack direction, active danger, recovery, and input feedback. Then identify decorative layers that may be reduced while those meanings remain.

Make the tiers explicit. A lower tier might reduce distant detail, secondary particles, shadow contribution, or decorative surface variation. It should not silently remove the only readable sign of an active hit region. Design the fallback signal first and test it at actual screen size.

Measure the result in the target engine and on representative devices. A smaller GLB does not automatically mean less runtime memory, fewer transparent pixels, fewer draw calls, or a faster first playable state. Each of those is a separate budget. Record the test scene, device, camera path, quality setting, and warm or cold loading condition so that later comparisons remain meaningful.

## A useful model budget conversation

When a mesh is too expensive, identify where its cost contributes to the image. Silhouette edges, close-up forms, and important deformation may deserve geometry. Flat hidden surfaces or repeated tiny details may not. Avoid assigning one triangle limit to every asset regardless of size, screen coverage, and role.

For a cinematic, distinguish a hero asset used briefly in a controlled shot from a frequently visible gameplay asset. That distinction still requires a memory and loading plan; it does not excuse unbounded detail. A cutscene that starts with missing textures fails the intended experience even if its final frame is beautiful.

## Evidence required from Claude

Deliver paired captures from the same camera at each tier, a statement of preserved gameplay meaning, and measured target-engine results. Do not cite the conference's BabylonJS context as proof of Roblox behavior. The current batch has downloaded the talk and inspected eight samples; it has not profiled a production SMASH scene. The value of the study is a repeatable question and a controlled comparison, not an unsupported optimization claim.
