---
title: "Procedural simulation is an authoring source not a Roblox export"
tags: [research, vfx, authoring-tools, ai-workflow]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Procedural simulation is an authoring source not a Roblox export

Related: [Authoring tools index](INDEX.md) · [VFX Production Specialist](../../../14%20Studio%20Production/Agents/VFX%20Production%20Specialist.md)

## Pick the destination before building the simulation
A procedural Blender effect can produce useful shape and motion without being something Roblox can directly execute. A controlled swirl of fragments might become a few authored meshes with runtime transforms, a rendered particle flipbook, or reference footage for a simpler effect. These outputs retain different information. Choosing the destination first prevents an assistant from building an expensive simulation and then inventing a conversion step to justify it.

Blender's official Geometry Nodes documentation describes reusable modifier node groups. Simulation zones carry state between frames, while baking preserves intermediate geometry. The baking manual explicitly says its geometry cache format is not intended as an interchange format and does not guarantee compatibility between Blender versions. Those distinctions are the source-backed boundary. The representation choices below are original production guidance. [Geometry Nodes modifier](https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/geometry_nodes.html), [simulation zones](https://docs.blender.org/manual/id/4.5/modeling/geometry_nodes/simulation/simulation_zone.html), [baking](https://docs.blender.org/manual/id/4.5/modeling/geometry_nodes/baking.html).

## Three outputs for a magnetic debris study
For a proposed Magneto study, build a small number of metal pieces whose sources and destinations remain visible. If their individual depth and silhouette matter during a camera move, preserve them as geometry with authored paths. If the detail is a distant dissipating cloud, a rendered sequence may communicate enough. If the simulation repeatedly obscures the target or changes the final pose, use it only as motion reference and author a simpler deterministic arrangement. The research does not select or replace Magneto's actual kit.

Define which properties may vary: fragment rotation, minor separation and secondary drift could be adjustable, while contact location, attack direction and the frame of the main release remain fixed. Letting a random seed determine the only readable impact moment makes the effect difficult to coordinate with animation. An AI can propose parameters, but the artist needs a small set that changes meaningful visual decisions. A hundred exposed sliders do not automatically create useful control.

## Bake and render with evidence
A cached viewport playback is not the same artifact as an exported asset. Record the Blender version, scene revision, seed, frame range and bake location. Render a selected frame after reopening the saved project, then compare it with the original capture. For a stateful simulation, confirm that the intended cache exists before requesting isolated frames out of order. If the result differs, investigate missing state or changed dependencies instead of treating it as harmless visual randomness.

The local executable metadata found in this pass reports Blender 4.4; the consulted manuals include 4.5. Consequently, this note does not promise newer node features in the installed environment. A future implementation should probe the exact nodes and bake behavior needed. No simulation, bake or exporter was run for this research.

## What to preserve and what to simplify
For the geometry route, check recognizable silhouette, pivot, dimensions and material slots after the eventual target-engine import. For the flipbook route, check alpha, framing, texture layout and phase progression. For the reference-only route, retain the observed interval and explain which motion principle will be authored manually. Each route has a different acceptance test, so a single green check marked exported is inadequate.

The failure to avoid is treating procedural complexity as visual quality. If the player cannot identify the source of the metal or the direction of its release, increase structure before increasing fragment count. Only an accepted G may choreograph restraint or knockdown; procedural debris does not authorize an ordinary move to trap a player. The best procedural setup gives the artist precise control over force, rhythm and cleanup while remaining replaceable by a cheaper representation when that preserves the visual message.

## Source record

- [Geometry Nodes modifier](https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/geometry_nodes.html) — Official indexed text consulted; direct open failed.
- [Simulation zones](https://docs.blender.org/manual/id/4.5/modeling/geometry_nodes/simulation/simulation_zone.html) — Official indexed English source sections consulted.
- [Geometry baking](https://docs.blender.org/manual/id/4.5/modeling/geometry_nodes/baking.html) — Cache/interchange and version limitations verified in indexed official text.

## Connected production questions

- [Simulation caches and baked output provenance](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Simulation%20caches%20and%20baked%20output%20provenance.md) — Keep cache evidence separate from final exports.
- [Magneto](../../../04%20Characters%20and%20Pop%20Culture/Cinematic%20Atlas/Character%20candidates/Magneto.md) — Applies procedural assembly to a specific identity and overlap problem.
- [AI Blender scripts as reproducible authoring jobs](AI%20Blender%20scripts%20as%20reproducible%20authoring%20jobs.md) — Packages the procedural setup into a reproducible job.
- [From rendered frames to a verified flipbook contract](From%20rendered%20frames%20to%20a%20verified%20flipbook%20contract.md) — Defines one possible representation after rendering.

*Research only. No live application changes, installations, purchases, new effect generation or runtime tests were performed in this authoring-tools pass.*
