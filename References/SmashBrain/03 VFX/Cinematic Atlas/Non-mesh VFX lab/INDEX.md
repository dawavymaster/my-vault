---
title: Non-mesh VFX lab
date: 2026-10-16
tags: [index, vfx, non-mesh, offline-experiment]
---

# Non-mesh VFX lab

An original analytic pulse and spark experiment with two controlled color variants. Thirty-two transparent 240-pixel frames, two 1024-pixel atlases, and direct dark/light diagnostics were authored offline without downloaded assets. The darker ring improves contrast on the chosen light field while reducing luminosity on dark; pale sparks and HUD-like symmetry remain unresolved.

The evidence includes 14 initial checks, 9 independent saved-image checks with deliberately damaged copies, 16 paired revision comparisons, and 32 fresh-process decoded-frame comparisons. These are separate bounded test groups. No Roblox or Forge integration was run, and gutter checks do not certify GPU filtering.

- [Analytic pulse construction with straight alpha](Analytic%20pulse%20construction%20with%20straight%20alpha.md) — 483 original body words.
- [Sparks follow birth and age instead of frame counters](Sparks%20follow%20birth%20and%20age%20instead%20of%20frame%20counters.md) — 485 original body words.
- [Sixteen atlas cells and the duration they actually encode](Sixteen%20atlas%20cells%20and%20the%20duration%20they%20actually%20encode.md) — 459 original body words.
- [Alpha and gutter checks that reject bad exports](Alpha%20and%20gutter%20checks%20that%20reject%20bad%20exports.md) — 473 original body words.
- [Changing only ring color reveals a background tradeoff](Changing%20only%20ring%20color%20reveals%20a%20background%20tradeoff.md) — 481 original body words.
- [Translate the sprite experiment into a bounded Roblox test plan](Translate%20the%20sprite%20experiment%20into%20a%20bounded%20Roblox%20test%20plan.md) — 472 original body words.

Inspect [the v1/v2 comparison](Artifacts/color-v1-v2-dark-light.png), [the full evidence manifest](Artifacts/evidence-manifest.json) and [the editable renderer](Artifacts/pulse_lab.py).

Related: [Cinematic VFX Atlas](../../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/INDEX.md) · [Procedural motion lab](../../../02%20R6%20Animation/Cinematic%20Atlas/Procedural%20motion%20lab/INDEX.md) · [VFX and AI](../VFX%20and%20AI/INDEX.md)
