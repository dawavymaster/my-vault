---
title: 82 Lightning breakdown - background tests do not reveal implementation
date: 2026-10-26
tags: [VFX, nonmesh, Forge, evaluation, optimization]
evidence: sampled-images-primary-documents-original-exercises
implementation_tested: false
---

# 82 Lightning breakdown - background tests do not reveal implementation

## Source observations

[Gali's Lightning VFX and Breakdown](https://www.youtube.com/watch?v=hxZbz_pIUI8) was already present locally and was reused without counting another download. Twelve overview and sixteen focused samples were inspected. Early images show a luminous yellow orb, a floor ring and branching accents against a light Studio environment. Later images show a similar effect against a much darker background. The breakdown section separates a bright cluster to the left, a central orb and a floor ring to the right; later samples leave isolated branches or small residual glows.

That separation is useful evidence of visual layers. It does not reveal the exact Roblox classes, texture atlas, authoring plugin, emitter count or original performance budget. The clip contains an isolated effect demonstration with editor presentation, rather than a character-driven cinematic. It is retained as valuable VFX research and contributes zero to the strict cutscene-media target. This distinction prevents library size from replacing relevance.

## Original non-mesh plan

Propose a three-layer study in Forge: a central energy body, a spatial direction cue and a ground-contact cue. A ParticleEmitter can be considered for the body, Beams for directed branches and a carefully oriented particle or other supported non-mesh treatment for the ground cue. The proposal must list alternatives and known limitations. A billboard-like particle may read well from one angle and collapse from another; a screen-facing disk is not a volume merely because its texture contains a shaded sphere.

Build a rotation test with the camera at frontal, oblique and near-edge views. Keep the effect's root fixed and move only the camera in the first pass. Then hold the camera and move the effect. This separates view-dependence from motion problems. Check attachment orientation, beam intersections and apparent detachment from the floor. Record which failures are acceptable for a fixed cinematic and which would break a freely moving gameplay camera.

Use both light and dark test environments. On dark ground, a small bright core can appear powerful; on bright sky it may lose its envelope or become a washed-out patch. Compare silhouette, hue separation and contact visibility at the same exposure settings before redesigning the effect. Do not compensate for every readability failure by adding more bloom. Additional light is a separate design decision from a bright texture, and its runtime cost requires measurement.

## Timing and evaluation

Author charge, commitment and decay as separate envelopes. The floor cue can announce a spatial relationship before the body reaches peak intensity. The branch accents can be brief and directional. Decay should leave enough of the character or environment visible to explain the outcome. Random emission should enrich the authored envelope rather than replace it with constant noise.

Claude should submit a carrier table, three camera angles, two background tests and a layer-by-layer comparison. Include a low-complexity version and measure both at the same camera position on the target device. Record frame-time samples and concurrent effect count rather than asserting that a small instance count guarantees speed. This is an evaluation plan, not a benchmark performed here.

Review a selected frame in grayscale and at reduced size. If only color distinguishes the source and impact, add shape or placement differences. If the floor ring is the brightest element during a hand action, decide whether it is stealing attention. If the desired shot depends on a single camera, label that dependency clearly so a later gameplay integrator does not assume universal readability. Compare the multi-source problem in [energy convergence](77%20Energy%20convergence%20-%20establish%20two%20causes%20before%20one%20result.md).
