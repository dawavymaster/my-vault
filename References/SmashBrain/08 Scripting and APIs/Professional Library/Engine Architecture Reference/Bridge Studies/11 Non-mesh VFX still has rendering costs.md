---
title: "11 Non-mesh VFX still has rendering costs"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 11 Non-mesh VFX still has rendering costs

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and engine boundary

Godot's GPU guide distinguishes draw/state overhead, geometry work, and pixel cost, and discusses the culling tradeoff when objects are combined. These are useful rendering concepts, but Godot's material and batching behavior is not a performance guarantee for Roblox. The study should guide hypotheses about the actual effect rather than declare all non-mesh techniques cheap.

## Original SMASH exercise

Design one energy impact using beams, trails, particles, light, and carefully limited geometry where needed. Give each layer a job: directional lead-in, contact accent, expanding volume, residual motion, or environmental response. Removing meshes does not remove the need for silhouette, depth cues, timing, or readable composition. A dense cloud of overlapping transparent sprites can still obscure the fighter and consume substantial rendering work.

Build three controlled variants with the same intended visual hierarchy: a baseline, a smaller screen-coverage version, and a reduced-layer version. Keep camera, duration, participant count, and action timing fixed. Measure the target engine while reviewing normal-speed footage. If reducing screen coverage helps more than reducing particle count, investigate pixel cost rather than blindly optimizing script loops.

Test the effect at both gameplay distance and a cutscene close-up. A layer that is inexpensive when distant can cover most of the screen near the camera. Also test several simultaneous users and an occluded scenario. The correct budget depends on the actual worst relevant composition, not just one attractive isolated preview.

## Artistic quality and tooling

Use VFX Forge as the existing authoring tool where available, while documenting the effect's layer contract and lifetime. Do not assume a tool's export automatically provides cancellation cleanup, multiplayer synchronization, or a mobile-safe budget. Those responsibilities remain visible in the implementation and review plan.

Review value hierarchy and timing before adding more layers. The contact moment needs a readable focal point; recovery should let the opponent and environment become legible again. Non-mesh depth can come from parallax, oriented beams, layered particles, occlusion relationships, and changing scale, but each technique must be judged from the intended camera. A flat effect does not become volumetric merely by increasing emission count.

## Acceptance and Claude prompt

A pass preserves the defining silhouette and rhythm while meeting a measured budget under the declared camera and concurrency range. It reports the tradeoffs and any untested devices. It does not treat lower polygon count as sufficient evidence of optimization or call a blurred screenshot proof of VFX quality.

“Give every VFX layer a visual purpose and lifetime. Build matched baseline, coverage-reduced, and layer-reduced variants, then compare target-engine cost and normal-speed readability. Prefer non-mesh techniques where they serve the design, but measure transparency and screen coverage. Use the existing VFX Forge workflow without assuming it solves runtime authority or cleanup.”

Source: [Godot 4.7 reference](../Reference/tutorials/performance/gpu_optimization.md). Review scope: First 6500 source characters: CPU/GPU bottlenecks, batching, material reuse, culling, pixel versus vertex cost, beginning of overdraw.

Related: [Bridge index](INDEX.md) · [08 Blend graphs cannot repair unsupported poses](08%20Blend%20graphs%20cannot%20repair%20unsupported%20poses.md) · [12 Optimization begins with the players bad moment](12%20Optimization%20begins%20with%20the%20players%20bad%20moment.md) · [Library index](../INDEX.md).
