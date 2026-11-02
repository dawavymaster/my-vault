---
title: Study a flipbook as shape light and alpha
tags: [vfx, flipbook, reference, image-analysis, quality]
date: 2026-10-25
---
# Study a flipbook as shape light and alpha

## Actual reference inspected

One official Roblox documentation image was downloaded and inspected: the [8Ã—8 explosion atlas](https://prod.docsiteassets.roblox.com/assets/lighting-and-effects/particle-emitter/8x8-Explosion.png). It is a1024Ã—1024 RGBA image containing64 cells of128Ã—128 pixels. The [local original](Media/Session007/roblox-docs-explosion-atlas.png) and an enlarged [selected-cell sheet](Media/Session007/atlas-selected-cells.png) are retained as study references. The crop sheet is a derivative view of the same image, not another reference video or eight newly discovered sources.

The accompanying guide recommends spacing between flipbook frames and notes that filtering can require additional spacing. It also warns that resource-constrained clients can deactivate flipbooks. [Primary particle guide](https://create.roblox.com/docs/effects/particle-emitters). No texture was uploaded or imported into the game during this study.

## The visible progression

The early cells move from almost no visible mark to a small yellow-white center with orange edges. Subsequent cells break that bright shape into irregular lobes. Later cells contain more dark smoke and less bright interior. The final region has a broad, soft, dark silhouette. Reading the sheet as a row-major inspection sequence makes the separation between a compact bright event and a larger smoky aftermath clear. It does not substitute for watching the actual particle playback.

The [analysis record](Records/particle-lab007.json) measured each cell using a declared alpha threshold of10/255. None of the64 cells had threshold-exceeding pixels on a cell edge. The largest thresholded alpha area occurred in cell57, while the peak alpha-weighted display-RGB luminance sum occurred in cell15. These are image measurements, not GPU cost, radiometric energy or judgments of artistic quality. The threshold was selected for this diagnostic and is not an official gutter specification.

For example, cell15 has1296 pixels above that alpha threshold and a weighted display-luminance sum of about678.83. Cell63 has4821 such pixels but a lower sum of about179.25. This supports a narrow observation: the later sampled shape is broader by this alpha measure while less bright by this particular image measure. It does not prove that the last cell will cover more visible screen area under every blending mode or background.

## What an AI author should learn

Ask for separate plans for silhouette area, bright-core area, interior breakup and fade. A single instruction to make the explosion grow does not specify those relationships. A convincing contact cue may become darker as it spreads; adding a large white core throughout can erase the aftermath's material character.

Preserve the intended anchor when preparing cells. An automatic crop-to-content operation on every frame can make the apparent center jump or make a growing shape appear constant-sized. Padding is part of the sequence contract. A centroid change is not automatically a defect because smoke can intentionally drift; distinguish movement in the artwork from accidental changes in cell placement.

Check transparent borders and compositing on multiple background values. The atlas having no pixels above one threshold at its edges does not prove that all mip levels are free of neighboring-cell contamination. That requires the actual sampler and intended scale. Similarly, alpha-weighted luminance is a screening statistic: it can find a surprising phase but cannot decide whether the scene feels powerful.

## Review exercise

For a new authored sequence, deliver the atlas, declared cell layout, anchor convention, a few representative cells and a phase table. Identify onset, contact, expansion, breakup and disappearance. State which measures are automated and which were visually inspected. Then preview in the intended engine and camera before claiming the flipbook works.

A low-resource fallback should retain the essential action cue even if animated texture detail is unavailable. That fallback is a proposed production requirement here, not an implemented Roblox setting. Choose it according to the ability's communication needs and verify it separately.

Related: [OneShot timing](27%20OneShot%20flipbooks%20couple%20shape%20timing%20to%20lifetime.md), [Shape contrast](25%20Spider-Verse%20effect%20layers%20-%20shape%20contrast%20before%20brightness.md), [Bright coverage limits](19%20Measure%20bright%20coverage%20without%20calling%20it%20quality.md).
