---
title: "Flipbook lifetime and texture sampling change the performance"
date: 2026-10-16
tags: [vfx, non-mesh, flipbooks, textures, timing, alpha]
status: researched-production-guidance
implementation: false
---

# Flipbook lifetime and texture sampling change the performance

## A flipbook is an animated shape, not a texture collection

Define the internal action of the texture: gather, expand, curl, split, erode, or vanish. Then decide how that action relates to the body's preparation, contact, and recovery. An atlas of individually attractive but unrelated cells can create flicker instead of motion. A coherent atlas should preserve enough spatial relationships for the viewer to follow its transformation.

Roblox's ParticleEmitter API distinguishes OneShot playback, which spreads the sequence over particle lifetime and ignores FlipbookFramerate, from repeating modes. FlipbookBlendFrames controls crossfading between cells. [ParticleEmitter flipbook contract](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter). The particle guide recommends spacing around frames because texture filtering can otherwise contaminate neighboring cells, and notes that clients may deactivate flipbooks under memory pressure. [Flipbook guide](https://create.roblox.com/docs/effects/particle-emitters).

## Use two clocks in the authoring sheet

Record the effect's external phase and the texture's internal age. For a proposed contact puff, external time identifies when it is born at the hit location; internal age identifies when it reaches its broadest contour and when breakup begins. Increasing lifetime can shift those internal moments. A request for longer residue should not accidentally delay the primary impact bloom.

Create a phase table with normalized ages and named shape events, then translate it to seconds for the chosen particle lifetime. Do not treat the number of atlas cells as equivalent to duration. A larger atlas can describe more intermediate shapes at the same duration, or a longer duration with the same perceived cadence. Those choices serve different visual goals and memory costs.

Compare crossfaded and discrete cell changes. Crossfading can soften a transition but can also reveal two overlapping silhouettes, weakening a sharp graphic burst. Discrete changes can preserve a designed accent but expose poor contour continuity. Choose the mode from playback at the actual screen size. A zoomed atlas preview is useful for texture defects, not sufficient evidence for the final effect's rhythm.

## Inspect the sampling footprint

Give every cell consistent bounds and a deliberate pivot region. A shape that shifts its center unpredictably can make the particle wobble even if its world trajectory is stable. If the shape expands asymmetrically for a reason, preserve that direction consistently across the sequence and account for the particle's rotation policy.

Inspect transparent margins at multiple display sizes. A clean full-resolution PNG can develop seams, dark fringes, or neighboring-frame traces when minified. Test against light and dark backgrounds because alpha-edge errors reveal themselves differently. Do not resolve an opaque halo by blindly increasing emission brightness; that may hide it against black while making it worse against pale terrain.

Keep texture generation separate from upload readiness. Record source dimensions, cell layout, intended ordering, color/alpha handling, asset identifier when available, and whether the image loaded successfully in the target environment. A generated atlas on disk is not a functioning Roblox effect. If the asset is unavailable, use a clearly labeled placeholder only for layout testing and do not approve the final appearance from it.

## Retiming and fallback decisions

When revising lifetime, test the main shape event and disappearance separately. When reducing texture resolution, compare the contour's defining features rather than simply checking that the image exists. When disabling flipbook animation for a lower-quality tier, select an intentional static fallback or a simpler layer that preserves contact direction. A random cell from the middle of a smoke transition may convey neither impact nor dissipation.

A replay test should also distinguish macro-level phase determinism from per-particle randomness. The impact can begin at the same semantic moment while individual sparks vary. Do not claim exact pixel-identical replay unless every relevant source of variation and the actual renderer have been controlled and measured.

Claude prompt: "Provide the external birth phase and internal shape timeline. Explain the effect of lifetime on OneShot playback. Inspect cell order, pivots, alpha edges and small-screen filtering. Compare crossfaded and discrete playback, then specify a meaningful static fallback. Label source generation, upload, playback and device testing separately."

No atlas was generated, uploaded, or rendered in Studio in this track. The proposed checks extend the earlier general non-mesh notes with a concrete texture-transfer and retiming contract.

Related: [Engine and lifecycle index](INDEX.md) · [Birth and replay](05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) · [Device quality tests](06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) · [Earlier phase guidance](../../R6%20Production/Direction%20and%20VFX/Animate%20the%20effect%20across%20the%20whole%20attack.md)
