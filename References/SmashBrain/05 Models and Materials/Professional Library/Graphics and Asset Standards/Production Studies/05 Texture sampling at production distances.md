---
title: "05 Texture sampling at production distances"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 05 Texture sampling at production distances

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [VkSamplerCreateInfo](../Vulkan/VkSamplerCreateInfo.md), [glTexParameter](../OpenGL/glTexParameter.md), [Texture Data](../glTF/Texture%20Data.md).

The sampler references distinguish magnification, minification, wrapping and mip-level behavior. These distinctions explain why a texture can look sharp in an image editor and unstable on a receding surface. They do not imply that Roblox exposes a Vulkan sampler object to the developer.

Review a texture at its actual projected size, not only at one-to-one image scale. Include the closest intended camera, the ordinary gameplay view and a distant view. For a floor or wall, include a grazing angle. Keep the camera path repeatable so an iteration changes the asset rather than the test.

Separate insufficient texture information from sampling artifacts. A low-resolution label may genuinely lack detail. A high-frequency stripe pattern may shimmer because it is too dense for the projected image. Increasing image dimensions can preserve more excessive frequency and make the practical problem worse. Simplifying the pattern or changing its apparent scale may be the correct artistic repair.

For a Metropolis façade, reserve high-frequency detail for surfaces seen close enough to read it. Preserve the major panel rhythm and landmark silhouette at distance. For a cinematic physical prop, a close-up label can have a different budget because the shot establishes its importance. Do not make every background object meet the close-up standard.

Inspect UV seams under repeat and clamp behavior where those choices are supported. A border that works in one sampling mode may reveal unrelated neighboring pixels in another. Treat texture padding and atlas neighbors as part of the export contract. Keep a record of destination behavior instead of assuming it matches a source viewer.

Acceptance means the surface remains stable through the intended camera range and retains the information the player needs. Claude should provide the fixed camera path, close/middle/far comparisons and a statement of whether the repair changed source detail, layout or supported runtime settings. This note proposes that review; it does not claim a sampling experiment was performed.

Related: [02 Color textures versus numerical material maps](02%20Color%20textures%20versus%20numerical%20material%20maps.md), [07 Camera projection and reference matching](07%20Camera%20projection%20and%20reference%20matching.md), [15 Model texture memory and LOD as separate budgets](15%20Model%20texture%20memory%20and%20LOD%20as%20separate%20budgets.md), [Study index](INDEX.md).
