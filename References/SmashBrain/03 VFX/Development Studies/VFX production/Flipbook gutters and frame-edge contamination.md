---
title: "Flipbook gutters and frame-edge contamination"
tags: [development, art, vfx-production]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Flipbook gutters and frame-edge contamination

Roblox recommends spacing around flipbook frames because filtering can sample neighboring image regions. [Official flipbook guidance](https://create.roblox.com/docs/effects/particle-emitters).

A SMASH flipbook atlas should be reviewed as both an animation and a texture layout. Each frame needs room for its visible shape and its fading edge. Cropping tightly to save atlas area may introduce a rectangular border or a sliver of the next frame when the effect becomes small on screen. This is especially noticeable on bright energy against Gotham's dark backgrounds.

Keep the visual center consistent unless deliberate internal movement is part of the design. A burst that jumps between frame centers reads like a vibrating billboard. Inspect the first and last frame separately: an abrupt first opaque shape or a nonempty final frame can produce a pop even when the middle animation is attractive. Use a controlled neutral background plus bright and dark map references to distinguish alpha problems from color contrast problems.

A failure is a clean close preview that develops colored seams at distance or during a camera pullback. For a future validation, compare several display sizes and viewing angles at multiple graphics settings. Hold a few individual atlas frames to identify whether contamination comes from the texture boundary, frame selection or opacity. Record the atlas layout and intended playback mode with the asset. Do not infer that a larger source image solves every defect; wasted transparent area, excessive unique textures and inconsistent frame composition require different fixes.

Related: [Discipline index](INDEX.md) · [Flipbook fallback that preserves the effect message](Flipbook%20fallback%20that%20preserves%20the%20effect%20message.md) · [Lighting responses for Gotham and Metropolis effects](Lighting%20responses%20for%20Gotham%20and%20Metropolis%20effects.md) · [Asset readiness and honest visual fallbacks](Asset%20readiness%20and%20honest%20visual%20fallbacks.md)

## Sources and evidence scope

- [Roblox - Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)
