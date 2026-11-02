---
title: "13 Transparent layer cost and non-mesh VFX budgets"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 13 Transparent layer cost and non-mesh VFX budgets

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [glBlendFunc](../OpenGL/glBlendFunc.md), [glDepthFunc](../OpenGL/glDepthFunc.md), [VkPipelineColorBlendStateCreateInfo](../Vulkan/VkPipelineColorBlendStateCreateInfo.md).

Blending and depth references describe distinct rendering operations. They support a useful mental model for investigating effects: transparent appearance can require work for overlapping screen regions even when the world objects seem small. The exact cost depends on the actual renderer and device, so particle count alone is not a sufficient budget.

Design a reproducible worst-view test before optimizing. Record the camera, resolution, scene, number of actors and active effects. Include a close view where large transparent layers fill the screen and a combat view with several simultaneous events. Compare the same action sequence rather than unrelated screenshots.

List each layer's job: source cue, travel, contact, residual atmosphere or decoration. Remove one layer at a time and measure the change with the supported profiler. If a large decorative glow contributes little information but a large frame-time cost, reshape or shorten it. Preserve the core attack direction and contact. Do not reduce a necessary warning simply because it is visually expensive.

For a non-mesh Thor burst, a smaller number of well-directed layers may communicate more than a stack of broad soft billboards. Review screen coverage, overlap duration, particle lifetime and concurrency. A burst that is affordable alone may fail when several players use it near the same camera. Pooling or object reuse, if appropriate to the implementation, does not automatically eliminate the rendering cost of drawing the effects.

Compare CPU and GPU evidence before assigning blame. If frame time improves mainly when resolution or screen coverage changes, that is a clue worth investigating, not proof of a single bottleneck. If script time rises with effect creation and cleanup, investigate lifecycle work separately. Report measurements and uncertainty.

Acceptance requires a before/after capture from the same workload, preserved readability and correct cleanup after interruption. Record target device and quality settings. No effect or profiler test was run in this batch; this is an original measurement plan. Claude should never claim an effect is optimized solely because it uses non-mesh presentation.

Related: [04 Alpha modes and readable effect edges](04%20Alpha%20modes%20and%20readable%20effect%20edges.md), [16 Diagnose CPU GPU and waiting before optimization](16%20Diagnose%20CPU%20GPU%20and%20waiting%20before%20optimization.md), [17 Effects concurrency admission and graceful degradation](17%20Effects%20concurrency%20admission%20and%20graceful%20degradation.md), [Study index](INDEX.md).
