---
title: "Flipbook fallback that preserves the effect message"
tags: [development, art, vfx-production]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Flipbook fallback that preserves the effect message

Roblox documents that memory pressure can disable flipbooks and that texture reuse reduces their memory cost. [Official limitation](https://create.roblox.com/docs/effects/particle-emitters).

SMASH should not make an essential attack cue depend entirely on animated texture detail. Define a fallback that preserves origin, direction and phase using a simpler already-available representation. For example, an animated turbulent shell might degrade to a restrained static edge plus the same directed core. This is a research pattern, not approval to change a specific hero's existing effect.

Design the rich and fallback versions together. They should share the same release moment, approximate footprint and ending. The fallback may lose internal texture motion, but it must not disappear earlier in a way that suggests the attack is safe. Conversely, keeping a bright static sprite for the rich version's entire lifetime can make a harmless tail look active.

The failure case is a low-memory device showing only decorative sparks while the main threat shape vanishes. Another is an unavailable atlas displaying a default sparkle that looks like a different ability. For future validation, intentionally substitute the fallback, hide the animated layer and inspect the action from the target's view. Compare recognition and timing before comparing beauty. Document which assets the fallback itself requires and how their availability is established. A fallback that depends on another equally fragile large texture does not reduce the failure. Keep asset readiness distinct from graphics quality, because either can remove a presentation layer.

Related: [Discipline index](INDEX.md) · [Flipbook gutters and frame-edge contamination](Flipbook%20gutters%20and%20frame-edge%20contamination.md) · [Quality tiers that preserve phase and threat meaning](Quality%20tiers%20that%20preserve%20phase%20and%20threat%20meaning.md) · [Asset readiness and honest visual fallbacks](Asset%20readiness%20and%20honest%20visual%20fallbacks.md)

## Sources and evidence scope

- [Roblox - Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)
