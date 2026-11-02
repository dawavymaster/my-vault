---
title: "Simulation caches and baked output provenance"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Simulation caches and baked output provenance

**Source basis:** Blender’s consulted development manual discusses simulation caching and disk baking. This is version-scoped research, not evidence about an installed solver or cache. [Blender development manual — Simulation Nodes](https://docs.blender.org/manual/en/dev/physics/simulation_nodes.html)

A fluid or Geometry Nodes simulation can produce attractive frames without being ready for reuse. Its result depends on initial conditions, frame order, solver settings, dependencies and the cache that was actually used. An AI assistant should treat a bake as a derived artifact with provenance, not as a mysterious folder that happens to contain files. Record the source scene revision, simulation range, relevant settings and output destination before starting an authorized bake.

Distinguish interactive cache, durable baked data and exported visual assets. A viewport preview may rely on cached states that disappear or change after a scene edit. A saved bake can support repeatable rendering, but an exported mesh or image sequence still needs its own validation. Keep the original procedural setup so the effect can be revised without reverse-engineering a final sprite sheet. Document which edits invalidate the bake and require regeneration. A changed emitter shape or timing should not silently reuse a stale cache because the output still looks plausible.

The failure case is an interrupted machine session followed by a render that mixes old and new simulation frames. Another is rendering frames out of order before the simulation is properly prepared, producing inconsistent motion. The exact cache and baking workflow must be checked for the installed Blender version and simulation type. This research does not claim that a particular installed solver, GPU configuration or cache directory has been inspected. It provides the record that a future authorized run should create.

Proposed checks include a frame inventory, missing-frame detection, source and settings hashes, and visual comparison at the beginning, peak and end. Reopen a copy of the saved scene and confirm that the intended bake is used before treating it as reproducible. If regeneration is necessary, write to a new revisioned output location and compare rather than replacing the only approved result. A bake that produces a beautiful peak but lacks a valid ending remains incomplete. The useful deliverable is a traceable simulation-to-render chain with explicit recovery steps and no claim that offline simulated motion automatically runs inside Roblox.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Texture pass baking without accidental lighting](Texture%20pass%20baking%20without%20accidental%20lighting.md) · [Flipbook temporal sampling and atlas assembly](Flipbook%20temporal%20sampling%20and%20atlas%20assembly.md) · [Resumable authoring after failed tool calls](Resumable%20authoring%20after%20failed%20tool%20calls.md) · [Existing study: Asset readiness and honest visual fallbacks](../../Development%20Studies/VFX%20production/Asset%20readiness%20and%20honest%20visual%20fallbacks.md)
