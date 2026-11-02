---
title: "Translate the sprite experiment into a bounded Roblox test plan"
date: 2026-10-16
tags: [vfx, non-mesh, offline-experiment, evidence]
status: offline-tested-runtime-untested
---

# Translate the sprite experiment into a bounded Roblox test plan

The artifact is ready for a future isolated integration test, but no Roblox texture upload, ParticleEmitter creation or Forge operation occurred in this experiment. The PNGs, manifest and scripts provide a reproducible input. They do not provide an asset identifier, an engine-tested playback configuration or a move implementation. Keeping that distinction explicit prevents a research texture from being promoted merely because its atlas dimensions look plausible. The test proposed here is a new action for an authorized development session, not work already performed during this research campaign.

The first test should separate texture correctness from gameplay behavior. Place one emitter in a disposable scene with a fixed camera, one known background and no combat logic. Record the actual Studio version, texture identifier, particle size, lifetime, orientation and all flipbook settings used. Keep color and transparency controls neutral initially so that they do not silently recolor or double-fade the authored sequence. Texture alpha and an emitter transparency curve are separate inputs; changing both at once would obscure whether a missing late ring came from the PNG or the runtime configuration.

Current official [ParticleEmitter documentation](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) describes OneShot playback across Lifetime, with FlipbookFramerate not applying in that mode. Start-random and frame-blending controls also affect interpretation. The initial comparison should explicitly choose these behaviors and capture playback rather than inherit defaults. The existing row-major order is verified offline only. Compare identifiable early, middle and blank tail cells against the stored sequence. If observed traversal differs, fix the mapping and preserve the old atlas as evidence. Do not claim success from one attractive still that could hide reversed or repeated frames.

The next comparison should isolate blending and background. The class documentation describes LightEmission as a blend control rather than environmental lighting. Consequently, the current linear-light source-over preview cannot predict an additive setting. Test dark and light surfaces with each chosen configuration, keeping texture, camera and particle size fixed. The [particle guide](https://create.roblox.com/docs/effects/particle-emitters) also describes graphics-quality differences and possible flipbook deactivation under memory pressure. That supports a later fallback and device investigation; it does not establish that this small experiment already meets a mobile performance budget.

Cleanup needs its own observable check. The class reference distinguishes stopping new emission from clearing existing particles. A future test should capture the normal ending and an interrupted ending, then verify that no old particle remains visible after the intended cleanup. The offline seed controls baked spark trajectories only; it is not a native emitter seed or network synchronization contract. The ring would remain cosmetic unless a separately reviewed gameplay system assigned meaning to it. No area denial, forced movement, stun, knockdown or input suppression follows from this texture. Preserve approved locomotion and UI, and the project's G-only stun and knockdown rule. Integration should end with measured observations and remaining defects, not with a claim that offline tests certified runtime behavior.

Evidence: [Evidence manifest](Artifacts/evidence-manifest.json) · [Atlas v2](Artifacts/pulse-atlas-v2.png) · [Repeatability](Artifacts/repeatability-results.json)

Related: [Sixteen atlas cells and the duration they actually encode](Sixteen%20atlas%20cells%20and%20the%20duration%20they%20actually%20encode.md) · [Changing only ring color reveals a background tradeoff](Changing%20only%20ring%20color%20reveals%20a%20background%20tradeoff.md) · [Existing production context](../VFX%20and%20AI/ParticleEmitter%20compilers%20with%20bounded%20property%20contracts.md)
