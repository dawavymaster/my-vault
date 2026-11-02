---
title: "Runtime slow motion and hitstop"
tags: [research, animation, roblox, hitstop, timescale, track-h, claude-campaign]
date: 2026-10-25
---

# Runtime slow motion and hitstop

**Purpose:** cover the implementation side of hitstop and slow motion on Roblox, complementing [A05](../R6%20Combat%20Animation/05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md) (design and frame counts).

## Mechanism (own words)

**Hitstop with tracks.** `AnimationTrack:AdjustSpeed(0)` freezes a track at its current time; `AdjustSpeed(1)` resumes. Official docs confirm speed 0 pauses and that `TimePosition` plus speed 0 can freeze at a chosen point. For hitstop, freeze **both** attacker and victim tracks for the same number of frames.

**What a freeze does not stop:** physics velocities, tweens, particles, sounds and camera scripts keep running. A frozen pose while the root keeps sliding reads as a glitch.

**Community slow-motion module (MoonScale, 2025, lead):** a runtime timescale manager that stores baseline values as attributes and scales them by a timescale s:
- velocities × s;
- forces and accelerations × s² (gravity too, since it is an acceleration);
- times × s;
- animation track speeds managed with callbacks;
- a wait function that counts in-game seconds.
Special handlers are needed for things that can't be scaled directly (explosions, `ApplyImpulse`, tweens).

The s/s² rule is the important physics fact: halving time means velocities halve and accelerations quarter, otherwise trajectories change shape in slow motion.

## Exact proposal for SMASH hitstop

| Hit tier | Freeze (60 fps frames) | Also freeze |
|---|---|---|
| M1 hits 1-3 | 2-3 | Both tracks; victim root velocity held |
| M1 finisher, X/C/V | 4-6 | Plus trail emission paused |
| G impact | 8-12, then optional 0.3-0.5 s slow-mo at s = 0.25 | Scale gravity by s² during slow-mo |

Restore order: tracks to speed 1, then velocities, in the same frame.

## Application notes

- Hitstop is presentation; damage timing stays on the server. Freeze on each client when the hit is confirmed.
- G cinematic slow-motion should go through one timescale owner, never ad-hoc `AdjustSpeed` calls scattered across scripts.

## Failure checklist

- [ ] Only the attacker frozen (victim keeps moving).
- [ ] Root keeps sliding during the freeze.
- [ ] Speed restored to a value other than exactly 1.
- [ ] Slow-mo scales velocities but not gravity (floaty arcs).
- [ ] Several scripts each setting track speeds.

## Sources and what was read

- Roblox reference, AnimationTrack (AdjustSpeed, TimePosition): https://create.roblox.com/docs/reference/engine/classes/AnimationTrack. Read.
- DevForum resource (lead): "MoonScale - Slow Motion on Roblox", https://devforum.roblox.com/t/4143911. First post read.

## Evidence limits

Frame counts are proposals carried from Track A; MoonScale was not inspected.

## Next exercise

Implement a 3-frame dual-track freeze in a disposable place and check, frame by frame, that neither root moves.

Related: [Track H index](INDEX.md) · [Play/Stop behaviour](14%20Play%20Stop%20AdjustWeight%20AdjustSpeed%20exact%20behaviour.md) · [A07 contact holds](../R6%20Combat%20Animation/07%20Contact%20holds%20and%20impact%20frames.md) · [D14 hit-stop and impact spacing](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/14%20Hit-stop%20and%20impact%20spacing.md)
