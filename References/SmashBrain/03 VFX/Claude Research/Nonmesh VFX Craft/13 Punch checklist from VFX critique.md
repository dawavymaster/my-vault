---
title: Punch checklist from professional VFX critique
tags: [vfx, critique, review, checklist]
date: 2026-10-25
---
# Punch checklist from professional VFX critique

## Purpose
Turn recurring professional critique into a fixed review pass. Run it on any SMASH effect before calling it done.

## Mechanism (own words)
The same notes come up again and again in realtimevfx.com critiques, Riot guidance and VFX Apprentice teaching. One public thread (a stylized lightning strike) collected nearly all of them from several working artists:
- the overall effect takes too long;
- the impact burst should be only a few frames;
- the size curve is linear, stalls, then jumps;
- the shockwave fires about 0.1-0.15 s before the strike lands;
- the secondary shockwave is brighter, thicker and longer-lived than the bolt, so it steals attention;
- the bolt is too thin and dim relative to the impact;
- a blank frame inside the bolt would add snap;
- anchored lightning shouldn't scroll its texture.

VFX Apprentice adds: block timing with grey shapes first, because retiming a simple shape is far cheaper than retiming a finished multi-emitter effect.

## Roblox recipe: the 12-point punch pass
For each item, record pass or fail with a timestamp from a 60 fps capture:
1. **Contact sync:** the primary layer appears within ±1 frame (±0.017 s) of the animation contact frame.
2. **Peak early:** peak size and brightness by 25% of the effect's lifetime.
3. **Burst brevity:** the core flash lasts 2-5 frames (0.03-0.08 s).
4. **Non-linear curves:** no primary Size or Transparency NumberSequence has only two keys.
5. **Hierarchy:** in a greyscale grab, the core is the brightest, the ring second, smoke darkest.
6. **Proportion:** the secondary layer's on-screen area is under 2x the primary's at peak, and it's dimmer.
7. **Direction:** at least one layer is asymmetric along the force axis.
8. **Depth:** from a 90° side view, layers occupy at least 2 distinct depths (not one screen plane).
9. **Total duration:** inside the tier budget ([note 01](01%20Visual%20impact%20must%20equal%20gameplay%20impact.md)).
10. **Clean exit:** no particle older than the hard-cleanup time; trails cleared.
11. **Overlap:** 5 back-to-back triggers stay readable and inside the particle budget.
12. **Effects-off test:** with all VFX off, the animation still reads as a hit. If not, fix the animation, not the VFX.

## Failure checklist
- Scoring yourself without a capture (project rule: no self-awarded completion).
- Fixing a weak hit by adding layers instead of retiming.
- Testing only one trigger.

## Sources
- [Realtime VFX: stylized lightning strike critique](https://realtimevfx.com/t/lightning-strike-stylized-what-do-you-guys-think-update/1972): read; posts by Travis, Sirhaian, smou, Doggett, Feanix and x8alexander (community).
- [VFX Apprentice timing](https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx): read; grey-shape blocking.
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): read.
- Vault: [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md).

## Evidence limits
One forum thread is a small sample. The thresholds (±1 frame, 2x area) are original proposals.

## Next test
Run the 12-point pass on one existing SMASH M1 effect from a capture and log the failures in `99 Vault Administration/History/Open issues.md` if any are found.

Related: [Track index](INDEX.md) · [Claude VFX prompt and self-review pack](40%20Claude%20VFX%20prompt%20and%20self-review%20pack.md) · [Timing](03%20Timing%20anticipation%20impact%20dissipation.md)
