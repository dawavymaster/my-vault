---
title: "06 Material identity across lights and exposure"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 06 Material identity across lights and exposure

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [Materials](../glTF/Materials.md), [Material Structure](../glTF/Material%20Structure.md).

The glTF material model separates base color, metalness, roughness, normal and emissive contributions. Its specification also leaves aspects of rendering implementation open. A material therefore should be judged by consistent behavior across conditions, not by matching a single screenshot under an unknown environment.

Write a material identity statement: what the surface is, which parts are worn, which regions are painted and what the audience must recognize. Build a small reference set covering shape, surface response and context. Keep those observations separate from assumptions about exact physical values that cannot be measured from the reference.

Use a neutral inspection view and the intended game context. A shiny surface should reveal its shape under more than one reflection arrangement. A rough surface should retain readable large forms without requiring strong artificial edge glow. If the material only works under one rim light, examine its roughness and shape before multiplying lights.

For Gotham, the owner's dark, gritty direction and non-glowing characters remain constraints. Readability should come from composition, controlled value separation and appropriate scene lighting. Do not solve every shadowed costume region by making it emissive. For Kahndaq, restrained sand and rare gold should remain visually organized rather than becoming a patchwork of unrelated saturated materials.

When transferring a Blender look, record which elements were material data and which were lighting, exposure or post-processing. A baked highlight painted into base color can look plausible in the original view and wrong after the object turns. An emissive texture can make a component visible without reproducing the physical lighting response around it. These are different production choices.

Accept a material after a controlled comparison shows stable identity, intended hierarchy and no unexplained view-dependent artifacts. Claude should name the source evidence, distinguish measured facts from visual estimates, and explain each adjustment. This is original review guidance informed by the standard, not proof that a material was rendered or that every glTF feature survives the current Roblox importer.

Related: [02 Color textures versus numerical material maps](02%20Color%20textures%20versus%20numerical%20material%20maps.md), [14 Lighting and shadow budgets by visual responsibility](14%20Lighting%20and%20shadow%20budgets%20by%20visual%20responsibility.md), [18 Genre visual clarity and accessibility transfer](18%20Genre%20visual%20clarity%20and%20accessibility%20transfer.md), [Study index](INDEX.md).
