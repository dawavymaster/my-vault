---
title: "Concurrent effects and palette collision"
tags: [development, art, vfx-production]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Concurrent effects and palette collision

Roblox identifies layered transparency as a performance concern. [Official performance guidance](https://create.roblox.com/docs/performance-optimization/improve).

SMASH also has a visual concurrency problem: individually readable effects can merge into an unrecognizable field when several heroes act together. Build a palette collision matrix around adjacent colors, similar silhouettes and overlapping timing. Two red effects may still differ through direction, contour and rhythm; changing one to an unrelated color would damage hero identity without necessarily improving recognition.

Preserve a dominant structural shape for each effect family. A straight power path, a curved orbital form and a compact contact burst should remain distinguishable even in grayscale. Reserve the brief brightest accents for meaningful releases instead of allowing every background layer to peak simultaneously. Consider the combined screen footprint from the target's view, where nearby attacks may stack in depth.

A failure is a team fight in which red and purple effects become the same white patch because all layers add brightness at contact. Another is repeated expanding rings making harmless dissipation look like new threats. For future validation, compose pairs first, then a representative crowded exchange using the actual approved hero effects as a baseline. Ask viewers to identify origins and endings without sound. Record confusion by specific overlap, not as a vague judgment that the fight is busy. Performance measurements and recognition results should be kept side by side because reducing particle count alone may leave the most confusing shapes intact.

Related: [Discipline index](INDEX.md) · [Smoke occlusion envelopes around the contact point](Smoke%20occlusion%20envelopes%20around%20the%20contact%20point.md) · [Quality tiers that preserve phase and threat meaning](Quality%20tiers%20that%20preserve%20phase%20and%20threat%20meaning.md) · [An effect review matrix that finds different failures](An%20effect%20review%20matrix%20that%20finds%20different%20failures.md)

## Sources and evidence scope

- [Roblox - Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
