---
title: "Timing: anticipation, impact, dissipation"
tags: [vfx, principles, timing, curves]
date: 2026-10-25
---
# Timing: anticipation, impact, dissipation

## Purpose
Give every effect a phase plan in seconds before authoring any layers. Timing decides whether an effect feels punchy far more than particle count does.

## Mechanism (own words)
VFX Apprentice defines timing as everything between an effect's first and last frame and calls it the soul of the craft. Effects have three beats:
- **Anticipation:** a wind-up that warns.
- **Impact:** the pop.
- **Dissipation:** the graceful exit. Even instant effects need one.

Instant "impulse" effects skip the wind-up and start at peak. Crescendo effects pair fast and slow elements. Riot's guide wants a compressed, non-linear lifetime that **reaches peak value within the first quarter**, then erodes smoothly.

A Realtime VFX forum critique of a slow lightning strike gives concrete fixes:
- shrink the emitter from about 1.9 s to about 0.75 s;
- make the impact burst last only a few frames;
- make the size curve expand fast, then ease out, instead of growing linearly.

Pacing faster than a heartbeat (about 60 BPM) reads as aggressive; slower reads as calm or healing. In fighting games the effect must match damage timing exactly.

## Roblox recipe: the SMASH phase sheet
t=0 is the animation's contact frame (from Eclipse). At 60 fps, 1 frame = 0.0167 s.

| Phase | Light hit | Heavy hit | Charge-release |
|---|---|---|---|
| Anticipation | 0 to 0.1 s before contact (optional glint) | 0.15-0.35 s gather | held while charging; loops slower than 1 pulse per second |
| Impact peak | 0.00-0.05 s | 0.00-0.08 s | release frame + 0.05 s |
| Main body | to 0.2 s | to 0.4 s | 0.1-0.6 s |
| Dissipation | to 0.35 s | to 0.8 s | to 1.0 s |
| Hard cleanup | 0.5 s | 1.2 s | 1.5 s |

NumberSequence curve rules (time runs 0-1 over each particle's life, S is the target size):
- **Size, burst core:** keys (0, 0.4·S), (0.08, S), (0.25, 1.1·S), (1, 1.15·S). A fast pop, then nearly static.
- **Size, ring or shockwave:** (0, 0.1·S), (0.15, 0.7·S), (0.4, 0.9·S), (1, S). A hyperbolic ease-out.
- **Transparency, core:** (0, 0), (0.15, 0), (0.5, 0.6), (1, 1).
- **Transparency, smoke:** (0, 1), (0.1, 0.4), (0.6, 0.7), (1, 1). The fade-in avoids popping.

Never leave a primary layer's Size or Transparency curve as a straight two-key line.

## Failure checklist
- The impact layer fires before the limb arrives (check it against the contact frame).
- Growth is linear, stalls, then jumps.
- The shockwave outshines the hit core.
- The effect outlives the attacker's recovery.
- A heal or calm aura pulses faster than about 1 Hz.

## Sources
- [VFX Apprentice: what is timing in VFX](https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx): read; three beats, impulse versus rhythm, heartbeat pacing, blocking with grey shapes.
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): read; peak within the first quarter, short duration.
- [Realtime VFX: stylized lightning strike critique](https://realtimevfx.com/t/lightning-strike-stylized-what-do-you-guys-think-update/1972): read; concrete retiming advice (community).
- GDC 2018 bootcamp talk "Zip! Thwack! Ping! Animation Principles of VFX" by Mike Lyndon (gdcvault.com/play/1025301): listing summary only, not watched.

## Evidence limits
The phase durations are proposed SMASH defaults and need tuning against each move's frame data. The forum advice is community critique of a single effect.

## Next test
Block a heavy hit with only T_Core and T_Ring in grey. Try a peak at 0.05 s versus 0.15 s and review at normal speed. Keep the snappier version before adding any detail.

Related: [Track index](INDEX.md) · [Hit-stop and impact spacing](14%20Hit-stop%20and%20impact%20spacing.md) · [Emit burst and sequencing pattern](23%20Emit%20burst%20and%20sequencing%20pattern.md)
