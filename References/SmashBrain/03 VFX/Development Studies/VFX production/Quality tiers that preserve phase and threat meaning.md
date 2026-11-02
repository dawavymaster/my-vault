---
title: "Quality tiers that preserve phase and threat meaning"
tags: [development, art, vfx-production]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Quality tiers that preserve phase and threat meaning

Roblox notes that particle and beam appearance can vary across graphics settings. [Particle guidance](https://create.roblox.com/docs/effects/particle-emitters) and [beam guidance](https://create.roblox.com/docs/effects/beams).

A SMASH low-detail effect should tell the same story at the same time. Define essential layers by information: origin, direction, active phase and ending. Define optional layers by embellishment: tiny sparks, secondary arcs, distant dust and internal texture complexity. Remove embellishment first while retaining the action's recognizable outline. A lower tier that is merely smaller and shorter can misrepresent reach or duration.

Author comparison sheets for rich, reduced and fallback versions. Keep the same camera, background and event timing. Review from the target's view before the attacker's showcase view. The target must still identify the move and its transition into recovery. For ordinary abilities, no tier may imply a new stun or knockdown; those remain G-only rules.

A failure is reducing the bright central cue while retaining decorative residue, making a dangerous phase less visible than a harmless tail. Another is allowing fewer particles to produce a random empty frame during the key release. For future validation, compare recognition using silent clips and inspect repeated activations rather than one favorable sample. Then measure representative performance with several simultaneous effects. Record exactly which features are omitted and why. A tier is a deliberate alternate presentation contract, not an arbitrary global multiplier applied to every property.

Related: [Discipline index](INDEX.md) · [Flipbook fallback that preserves the effect message](Flipbook%20fallback%20that%20preserves%20the%20effect%20message.md) · [Trail attachment frames and ribbon twisting](Trail%20attachment%20frames%20and%20ribbon%20twisting.md) · [Concurrent effects and palette collision](Concurrent%20effects%20and%20palette%20collision.md)

## Sources and evidence scope

- [Roblox - Particle emitters](https://create.roblox.com/docs/effects/particle-emitters)
- [Roblox - Beams](https://create.roblox.com/docs/effects/beams)

<!-- development:bridge -->
## Cross-discipline consequence

[Graceful visual quality tiers](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Graceful%20visual%20quality%20tiers.md) — Tier design needs both readable phase evidence and measured client cost.
<!-- /development:bridge -->
