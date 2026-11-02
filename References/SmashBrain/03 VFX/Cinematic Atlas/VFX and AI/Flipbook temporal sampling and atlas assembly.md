---
title: "Flipbook temporal sampling and atlas assembly"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Flipbook temporal sampling and atlas assembly

**Source basis:** ParticleEmitter OneShot flipbooks span particle lifetime; their timing does not follow FlipbookFramerate. The atlas compiler must respect the selected playback mode. [Roblox ParticleEmitter reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)

A flipbook is a sampled animation, so frame selection is an artistic and technical decision. Uniform sampling can waste many cells on slow residue while undersampling the fast release that defines the effect. Begin with the intended playback duration and phase landmarks, then decide which moments need greater temporal attention. If the target playback mode assumes uniform frame timing, unequal source sampling will alter apparent speed; either design for that deliberately or retain uniform sampling and change the source animation.

Keep individual rendered frames as the master output and assemble the atlas as a reproducible derivative. Record frame order, grid layout, cell size, transparency treatment and the mapping from source time to cell index. Include an unmistakable diagnostic frame index in a temporary test atlas, never in the production art. The AI can then verify whether playback traverses the intended order rather than trusting a visually plausible mosaic. Exported frames should share a consistent camera, bounds and origin so the effect does not wobble inside its cell.

The failure case is an atlas assembled in a different row order from the consumer's expectation, making a plume repeatedly jump backward. Another is choosing a one-shot mode while also assuming an independent framerate setting controls it. The current ParticleEmitter documentation distinguishes playback modes, so the compiler must encode the selected semantics rather than expose conflicting controls. Do not infer the installed engine's behavior from an old tutorial alone. Atlas compatibility and visible timing require separate validation.

Proposed checks compare first, peak and final frames, then play the assembled sequence at intended speed over several backgrounds. Detect missing or duplicated cells and inspect changes in the occupied image bounds. Reconstruct a contact sheet from the final atlas to verify that assembly preserved the master order. Keep a reduced-frame variant for comparison, judging whether it retains the release and ending rather than merely reducing file size. This study focuses on time sampling and assembly; gutter contamination and fallback design remain linked existing topics rather than repeated explanations.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Depth stacks for planar explosion illusions](Depth%20stacks%20for%20planar%20explosion%20illusions.md) · [Simulation caches and baked output provenance](Simulation%20caches%20and%20baked%20output%20provenance.md) · [ParticleEmitter compilers with bounded property contracts](ParticleEmitter%20compilers%20with%20bounded%20property%20contracts.md) · [Existing study: Flipbook gutters and frame-edge contamination](../../Development%20Studies/VFX%20production/Flipbook%20gutters%20and%20frame-edge%20contamination.md)
