---
title: Texture resolution needs a visible purpose and a verified limit
tags: [modeling, texture, optimization, evidence, documentation]
date: 2026-10-25
---
# Texture resolution needs a visible purpose and a verified limit

## A current documentation conflict

The Roblox texture-specifications page read on2026-10-25 contains two different limits: its Resolution paragraph describes textures up to4096×4096, while a later UV-mapping bullet still states a1024×1024 maximum. The same page explains that displayed resolution can vary with device resources. [Primary specifications](https://create.roblox.com/docs/art/modeling/texture-specifications). This note records the inconsistency rather than silently selecting one number as the universal current limit.

The unresolved question is the scope of those statements and the actual destination configuration. It is not solved by an agent repeating the newest-looking number. A future implementation should record the asset type, import route, Studio/client version and device observation. No such destination test was run in this research session. Keep the master source separate from whatever production resolution is eventually chosen.

## Start with the shot

A close-up of a small emblem and a distant skyline facade place different demands on texture detail. Write the expected screen occupancy and camera use before choosing an image size. A physical object can be large in world units but occupy few pixels in the intended shot. Conversely, a small hero prop may fill the frame during a cinematic. This is an original planning method, not a promise that a particular world-size formula guarantees quality.

Specify which detail must remain visible: broad panel color changes, a readable symbol, a seam, roughness variation or fine scratches. Make each item observable in a saved target camera. If a detail is not visible there, increasing its resolution might only increase cost. If a silhouette is wrong, no resolution increase repairs it. Link the material review back to the geometry review instead of letting the texture budget become a substitute for modeling accuracy.

## Understand the arithmetic without inventing a benchmark

A4096-square image has16 times as many pixels as a1024-square image. A hypothetical uncompressed four-channel8-bit base level would contain64MiB rather than4MiB. Those are pixel-storage arithmetic examples, not measured Roblox memory. Compression, channel format, mipmaps, streaming, deduplication and runtime residency can change actual costs. Do not label that calculation a device profile.

An atlas can trade fewer resources for more complicated UV allocation. A shared texture can reduce duplication but make unrelated objects share a revision or resolution decision. A unique hero texture can isolate control but create extra storage and maintenance. Choose according to measured use, not a universal rule that atlases or unique maps are always superior. The current campaign has not benchmarked those alternatives in the live game.

## Proposed acceptance experiment

Take one approved physical prop and save the exact gameplay and cinematic cameras. Export three resolution variants from the same master. Keep material parameters and image interpretation fixed. Compare readability of the declared details, edge shimmer during motion, loading behavior and measured device cost in a safe test place when implementation is authorized. Review the smallest variant that meets the visible requirement before adopting the largest.

If the camera moves, use a temporal comparison; a still can hide instability. If a device is missing from testing, list that gap. If the engine selects a smaller resident mip, report the observed result rather than claiming the source image's full detail is displayed. This makes the production decision auditable and prevents the phrase high resolution from standing in for evidence.

## Prompt and stop rule

Ask Claude to state the visible purpose, source resolution, selected production resolution, map role, destination uncertainty and test evidence in one compact record. Reject an unexplained4096-everywhere policy. Also reject automatic downscaling that erases a required cinematic emblem. Stop escalating resolution when the target view no longer improves in a meaningful way, and investigate material interpretation or geometry if the apparent defect persists.

Related: [Roughness interpretation](08%20Roughness%20data%20can%20change%20the%20apparent%20finish.md), [Material and shape separation](03%20Separate%20material%20errors%20from%20shape%20errors.md), [Review packet](11%20A%20material%20review%20prompt%20that%20requires%20counterexamples.md).
