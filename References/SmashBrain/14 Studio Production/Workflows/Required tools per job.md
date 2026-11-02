---
title: Required tools per job
tags: [workflow, rules]
date: 2026-10-10
---
# Required tools per job

Owner tool rules, updated 2026-10-17: Eclipse Animator and VFX Forge are the selected primary animation/effect tools. This supersedes the older Blender-only animation route; maps and UI retain their existing tools.

| Job | Must use | Never |
|---|---|---|
| **Maps** (arenas, lobby, buildings, props) | **Blender** for every model + **Figma** for flat art (signs, ads, logos, posters, textures) | part-built blocky geometry, flat picture sprites pretending to be 3D |
| **Animations** (moves, ultimates, idles, runs, cutscenes) | **Eclipse Animator** for authoring; Blender for justified modeling/interchange work | unreferenced motion, invented APIs, unverified export parity |
| **UI** (menus, HUD, popups) | **Figma** design first, matching the [UI style guide](../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md) | building UI without looking at the references |
| **Effects / VFX** | **VFX Forge**, spatial non-mesh particles/beams/trails/flipbooks; Figma where flat-art preparation is needed | mesh VFX except Green Lantern constructs; undocumented runtime calls |

## Animation references (always)
- Every animation must be based on a reference. The main style source is **Injustice: Gods Among Us** (and Injustice 2): heavy, weighty, readable superhero moves, big wind-ups, impact frames, cinematic supers.
- Before animating a move, study the hero's matching Injustice move or super (or the closest equivalent), plus any files the owner already gave:
  - `C:\Users\hayks\OneDrive\Documents\ChatGPT\Roblox Studio\outputs\Animation177\`: owner's motion pack (README, preview stills, `SmashUniverse_Motion177.blend`, BlenderMotion177).
  - `C:\Users\hayks\OneDrive\Documents\ChatGPT\Roblox Studio\outputs\Four_Cutscene_Claude_Packages\` and `PrimeCutsceneBrief\`: cutscene briefs with reference images.
  - `C:\Users\hayks\OneDrive\Documents\RobloxGames\Blender\Anim178\`: existing rig library and gait builders (`anim178_lib.py build_rig('R6')`).
- Write down in the build folder which reference each move copies (move name + what was taken from it).

## Map references (always)
- Start every map from owner references (screenshots, comics, games) and write a BRIEF.md (style, palette, layout) before modelling, like `Blender/Metro186/BRIEF.md` and `Blender/HoJ187/BRIEF.md`.

Related: [UI style guide](../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md), [Blender pipeline](../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md), [Figma textures and moderation](../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md), [Owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

<!-- eclipse-forge-20261017 -->
Read [Eclipse and Forge training](../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md) before these tool-specific tasks. Inspect relevant references and the actual installed/export/runtime contract. Preserve approved locomotion, UI and control rules. A plugin event or physics feature does not authorize gameplay changes. No Eclipse-to-Forge automatic integration has yet been verified.
<!-- /eclipse-forge-20261017 -->
