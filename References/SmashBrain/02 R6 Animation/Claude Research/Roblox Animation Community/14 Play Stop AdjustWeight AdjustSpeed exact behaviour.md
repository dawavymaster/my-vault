---
title: "Play, Stop, AdjustWeight, AdjustSpeed exact behaviour"
tags: [research, animation, roblox, api, track-h, claude-campaign]
date: 2026-10-25
---

# Play, Stop, AdjustWeight, AdjustSpeed exact behaviour

**Purpose:** one table of the AnimationTrack behaviours that community threads keep getting wrong, with exact values, so combat code plays clips exactly as authored.

## Mechanism (official, own words)

| Call / property | Behaviour | Gotcha seen in the community |
|---|---|---|
| `Play(fadeTime=0.1, weight=1, speed=1)` | Weight rises from 0 to `weight` over `fadeTime`. Calling Play on a playing track restarts it | Restarting an idle every frame causes jitter (NPC thread 2693793: Running fires repeatedly; guard with an "is playing" flag) |
| Speed via Play | Third argument | Thread 1580231: `AdjustSpeed(30)` before Play had no effect; the fix was `Play(0, 1, speed)` |
| `TimePosition` | Can jump; only works while playing | Set after Play, not before |
| `Length` | 0 until the asset loads | Wait for `Length > 0` before using it for timing |
| `AdjustSpeed(0)` | Freezes the track (hitstop) | Remember to restore exactly 1 |
| Negative speed | Plays backward; Looped handles reverse | Useful for rewinds, rarely for combat |
| `AdjustWeight(w, fade)` | Moves WeightCurrent to WeightTarget over `fade` | Compare weights with a tolerance, not `==` |
| `Stop(fadeTime=0.1)` | Weight falls to 0 over fadeTime regardless of starting weight | After Stop, further Stop/AdjustWeight calls misbehave until Play is called again |
| `Stop(0)` | Immediate end | Docs warn: if Motor6D `MaxVelocity` is 0, joints freeze in place. Ensure MaxVelocity is high enough to snap |
| `Stopped` vs `Ended` | Stopped fires when playback finishes (may still be fading); Ended fires after the fade, in neutral pose | Use Ended to clean up or to hand back control |
| `DidLoop` | Fires on the update after a loop completes | May also fire at the end of a non-looped track; don't rely on that |
| `Looped` changed while playing | Takes effect after the current cycle | |

## Exact fade values for SMASH (proposal, extending A30)

| Situation | Fade in | Fade out |
|---|---|---|
| M1 strike | 0.03-0.05 s | 0.1 s |
| Hit reaction first frame | 0 | 0.15 s |
| Stance/guard overlay | 0.08 s | 0.1 s |
| Cinematic hand-off back to locomotion | 0.2 s | — |

The default 0.1 s fade equals 6 frames at 60 fps; it can swallow a 3-frame strike's anticipation entirely.

## Failure checklist

- [ ] Default 0.1 s fade on a strike.
- [ ] `AdjustSpeed` called before `Play` to set initial speed.
- [ ] Clean-up hooked to `Stopped` instead of `Ended`.
- [ ] `Stop(0)` on a rig with MaxVelocity 0.
- [ ] Track restarted every frame by an event that fires repeatedly.

## Sources and what was read

- Roblox reference, AnimationTrack: https://create.roblox.com/docs/reference/engine/classes/AnimationTrack. Read in full (properties, methods, events).
- DevForum (leads): 1580231 (https://devforum.roblox.com/t/1580231), 2693793 (https://devforum.roblox.com/t/2693793). Read.

## Evidence limits

Defaults are from the reference page; SMASH's actual fade values were not inspected.

## Next exercise

Read-only audit: list every `:Play(` call in SMASH combat code with its arguments and compare with the proposal table.

Related: [Track H index](INDEX.md) · [Suppress with tiny weight](15%20Suppress%20with%20tiny%20weight%20instead%20of%20Stop.md) · [Runtime slow motion and hitstop](35%20Runtime%20slow%20motion%20and%20hitstop.md) · [A30 layering](../R6%20Combat%20Animation/30%20Layering%20priorities%20weights%20and%20fades.md)
