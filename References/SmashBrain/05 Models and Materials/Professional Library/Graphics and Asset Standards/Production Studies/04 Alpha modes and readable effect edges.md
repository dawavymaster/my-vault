---
title: "04 Alpha modes and readable effect edges"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 04 Alpha modes and readable effect edges

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [Materials](../glTF/Materials.md), [glBlendFunc](../OpenGL/glBlendFunc.md), [glDepthFunc](../OpenGL/glDepthFunc.md).

The glTF material reference separates opaque, masked and blended appearance. OpenGL's blending and depth references expose different operations in a native renderer. Together they help explain why transparency is a pipeline decision rather than a single texture property. They are comparative references; ordinary Roblox scripting does not expose these API calls.

Start by stating what the edge represents. A cutout leaf, translucent glass and fading energy plume have different visual jobs. Choose the supported destination representation that fits the job. Do not assume that a source alpha channel alone determines the resulting sorting, depth or edge behavior.

Build a review arrangement with the effect against light and dark backgrounds, crossing an opaque object and overlapping a second instance. Examine both sides and a shallow viewing angle. A texture that looks clean over a black preview may show a colored fringe elsewhere. A large soft fade may look attractive alone while hiding a target when layered.

For a non-mesh energy slash, define a readable leading edge, a limited interior and a dissipating tail. Keep the effect's visual width tied to the action it represents. Increasing opacity to hide a weak texture often makes overlapping attacks unreadable. Increasing softness can erase the attack direction. Repair the design of the texture and its temporal evolution before adding more layers.

A cutscene close-up needs a separate review because the same world effect occupies more screen area. A shot-specific decorative adjustment must preserve event timing and meaning. The defender should not receive a misleading impression of reach simply because the owner's cinematic view is more dramatic.

Accept after normal-speed playback demonstrates clean contact, understandable direction and tolerable overlap from all required views. Record the tested presentation settings and the maximum overlap scenario. Reject a result whose success depends on a single dark background or a single flattering camera. No effect was implemented or played in this batch.

Related: [13 Transparent layer cost and non-mesh VFX budgets](13%20Transparent%20layer%20cost%20and%20non-mesh%20VFX%20budgets.md), [17 Effects concurrency admission and graceful degradation](17%20Effects%20concurrency%20admission%20and%20graceful%20degradation.md), [18 Genre visual clarity and accessibility transfer](18%20Genre%20visual%20clarity%20and%20accessibility%20transfer.md), [Study index](INDEX.md).
