---
title: "Smoke occlusion envelopes around the contact point"
tags: [development, art, vfx-production]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Smoke occlusion envelopes around the contact point

Overlapping transparent objects increase rendering work, and large particles occupy more screen pixels. [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) and [particle guidance](https://create.roblox.com/docs/effects/particle-emitters).

SMASH smoke should have an occlusion envelope: where it may hide detail, when that concealment peaks and when the opponent must become readable again. This is more precise than saying smoke should be light. A dense burst behind the target may frame the hit beautifully, while the same burst between target and camera erases the next decision.

Separate body volume from wispy breakup. Give the main cloud a deliberate opening or rapid thinning near the action's important silhouette. Use depth and offset in the composition before increasing opacity. A ring of thin smoke around a clear center can communicate force with less obstruction than a uniformly filled sphere. The correct shape depends on the approved move and camera, not on a universal preset.

The failure case is a clean single-hero showcase that becomes a wall of overlapping gray during a team fight. For future validation, place several repeated effects at nearby contacts and evaluate from a low gameplay camera. Measure how long the target's torso, hands and movement direction are hidden, then compare a revised cloud with identical timing. Inspect performance separately; visual readability can fail before frame rate does. Keep the owner's quick dissipation preference explicit, especially for ground dust and craters that should not linger into the next exchange.

Related: [Discipline index](INDEX.md) · [Burst timing that survives variable playback speed](Burst%20timing%20that%20survives%20variable%20playback%20speed.md) · [Lighting responses for Gotham and Metropolis effects](Lighting%20responses%20for%20Gotham%20and%20Metropolis%20effects.md) · [Concurrent effects and palette collision](Concurrent%20effects%20and%20palette%20collision.md)

## Sources and evidence scope

- [Roblox - Improve performance](https://create.roblox.com/docs/performance-optimization/improve)
- [Roblox - Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)
