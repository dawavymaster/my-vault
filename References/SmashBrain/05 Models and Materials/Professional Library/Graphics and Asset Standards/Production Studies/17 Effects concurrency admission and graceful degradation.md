---
title: "17 Effects concurrency admission and graceful degradation"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 17 Effects concurrency admission and graceful degradation

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [VkPhysicalDeviceLimits](../Vulkan/VkPhysicalDeviceLimits.md), [glGetQueryObject](../OpenGL/glGetQueryObject.md), [Materials](../glTF/Materials.md).

Graphics standards expose limits and measurements at an engine level, but they do not prescribe a suitable effects budget for a particular Roblox game. The production task is to choose a supported presentation policy that preserves player meaning under the actual maximum useful workload. A budget is incomplete if it only describes one effect in isolation.

List realistic concurrent scenarios: several fighters using abilities, a crowded spawn area, a cinematic interrupted by gameplay, or a camera close to multiple residual effects. For each, identify which cues remain essential and which are decorative. Define priorities from player information and composition, not merely from which effect was created first.

A graceful reduction policy can shorten decorative tails, reduce broad atmospheric layers or simplify distant presentation while retaining origin, direction, phase and contact. The exact controls depend on the installed implementation. Do not silently suppress a gameplay warning or make the defender's information worse than the attacker's.

For SMASH, maintain the non-mesh effect requirement outside Green Lantern constructs. This requirement is about the allowed authoring language, not an exemption from performance work. A wide transparent plume can still be expensive, and many independently updated objects can still create CPU cost. Measure both presentation and lifecycle behavior.

Test repeated admission and removal. An effect denied a decorative layer must still clean up correctly. A canceled action must not leave a reserved budget slot or an invisible active emitter. A reduced distant effect should not return at full strength with a visible discontinuity when the camera moves closer. These are proposed failure cases, not verified bugs in the current project.

Acceptance requires a documented concurrency scenario, measured before/after behavior and preserved essential cues. Claude should demonstrate the full-quality and reduced presentations side by side, then inspect their transitions. Report the policy's limits and unsupported controls. Never claim that a global particle count alone guarantees quality or performance across every genre and device.

Related: [11 Feature negotiation and honest fallbacks](11%20Feature%20negotiation%20and%20honest%20fallbacks.md), [13 Transparent layer cost and non-mesh VFX budgets](13%20Transparent%20layer%20cost%20and%20non-mesh%20VFX%20budgets.md), [16 Diagnose CPU GPU and waiting before optimization](16%20Diagnose%20CPU%20GPU%20and%20waiting%20before%20optimization.md), [Study index](INDEX.md).
