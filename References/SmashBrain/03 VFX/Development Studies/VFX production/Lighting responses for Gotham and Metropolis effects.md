---
title: "Lighting responses for Gotham and Metropolis effects"
tags: [development, art, vfx-production]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Lighting responses for Gotham and Metropolis effects

Particle light influence and emission are configurable, while post-processing can alter the final brightness and color. [Particle controls](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) and [post-processing](https://create.roblox.com/docs/environment/post-processing-effects).

An effect tuned against a black preview background is not a finished SMASH asset. Gotham needs dark, gritty scenes without glowing characters, while Metropolis has a brighter environment. Build a small lighting comparison with the same hero, effect scale and camera exposure assumptions. The effect should retain its element color and readable core without relying on a blinding white bloom.

Review the hero's material response separately from the effect. Increasing global brightness to rescue a dark aura can flatten the whole character and violate the intended map mood. Likewise, an additive-looking layer that is vivid at night may vanish against a bright sky. Consider a darker structural edge or more distinct silhouette before simply increasing intensity.

A failure is red energy becoming a white mass at its peak, erasing both hero identity and the target. Another is dark smoke disappearing in Gotham while obscuring everything in Metropolis. For future validation, compare peak, midlife and tail frames across both lighting contexts and at different quality settings. Include an unprocessed view as a diagnostic baseline. Record which layers depend on local lighting and which are intentionally stylized. This gives later adjustments a reasoned target instead of producing separate unexplained brightness patches for every map.

Related: [Discipline index](INDEX.md) · [Flipbook gutters and frame-edge contamination](Flipbook%20gutters%20and%20frame-edge%20contamination.md) · [Beam texture motion across changing lengths](Beam%20texture%20motion%20across%20changing%20lengths.md) · [Smoke occlusion envelopes around the contact point](Smoke%20occlusion%20envelopes%20around%20the%20contact%20point.md)

## Sources and evidence scope

- [Roblox - ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)
- [Roblox - Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects)
