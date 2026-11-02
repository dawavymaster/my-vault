---
title: "14 Lighting and shadow budgets by visual responsibility"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 14 Lighting and shadow budgets by visual responsibility

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [Materials](../glTF/Materials.md), [glDepthFunc](../OpenGL/glDepthFunc.md), [VkImageCreateInfo](../Vulkan/VkImageCreateInfo.md).

Material, image and depth references help separate surface response, stored rendering data and visibility operations. They do not provide a universal Roblox light budget. A useful lighting budget must be tied to the current engine settings, target devices and the information a scene needs to communicate.

Assign each light a responsibility before adding it: primary form, route guidance, character separation, atmosphere or a temporary event. Identify overlap and redundancy. A scene with many lights can still be unreadable if they all compete for attention or flatten the same surfaces. Begin with the smallest arrangement that communicates the intended space.

Test the same camera path with controlled changes to light and shadow participation where supported. Record frame-time behavior and visual consequences. Do not switch several unrelated settings at once and attribute the gain to one of them. Include the busiest intended fight or social gathering rather than an empty showcase.

For horror, preserve uncertainty while keeping essential interaction and navigation cues discoverable. Darkness that conceals a threat can be intentional; darkness that conceals every usable doorway may simply frustrate the player. For a competitive arena, make body relationships and actionable cues readable without turning every surface into an emissive sign. For a realistic scene, prioritize coherent lighting relationships over accumulating expensive local effects.

In Gotham, maintain the approved gritty night direction and non-glowing characters. A controlled background value, composition or localized environmental source may improve separation without violating that identity. In Metropolis, brighter architecture can guide movement, but landmark emphasis should remain organized. These are original art-direction applications, not claims about a tested scene.

Acceptance requires a visual responsibility list, measured comparisons and no lost essential information at the supported quality settings. Claude should state which shadows or lights changed, why the scene still works and which devices remain untested. A high-quality screenshot at one setting does not establish a scalable lighting solution.

Related: [06 Material identity across lights and exposure](06%20Material%20identity%20across%20lights%20and%20exposure.md), [16 Diagnose CPU GPU and waiting before optimization](16%20Diagnose%20CPU%20GPU%20and%20waiting%20before%20optimization.md), [18 Genre visual clarity and accessibility transfer](18%20Genre%20visual%20clarity%20and%20accessibility%20transfer.md), [Study index](INDEX.md).
