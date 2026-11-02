---
title: "Camera weight, lag and breathing"
tags: [research, animation, roblox, camera, feel, track-h, claude-campaign]
date: 2026-10-25
---

# Camera weight, lag and breathing

**Purpose:** record the community's camera "feel" techniques (lagging follow, breathing bob) with a frame-rate-safe correction, and decide what suits a fighter.

## Mechanism (own words)

**Weighted follow** (1331996, 23k views): make an invisible anchored part the `CameraSubject` and lerp it toward the head each render step: `subject.Position = subject.Position:Lerp(head.Position, 1/WEIGHT)`, with WEIGHT 20 (1 = no lag). Refinements in the same post:
- separate weights: horizontal 20, vertical 5 (screens are wider than tall);
- shift lock breaks because only the Humanoid subject auto-rotates; fix by rotating the root to the camera's flat look vector when the mouse is locked;
- disable the effect in first person (camera within 1 stud of head or subject) by restoring the Humanoid as subject.

**Frame-rate problem:** a fixed lerp fraction per frame converges faster at 144 fps than at 60. Safe form: `alpha = 1 - (1 - 1/WEIGHT)^(dt * 60)`, which equals 1/WEIGHT at 60 fps and stays consistent at other rates.

**Breathing bob** (2184881): drive `Humanoid.CameraOffset` with a sine wave of time, e.g. height = sin(t × speed) × 0.3 studs; combine with an idle wobble on another axis.

**Shake modules (2026 leads):** EZ Camera Shake v2, SpringShaker, a "screenshake that doesn't suck" module and an Ornstein-Uhlenbeck-based shake appeared in this year's top resources. Track A's [trauma model](../R6%20Combat%20Animation/06%20Camera%20shake%20with%20a%20trauma%20model.md) covers the design.

## Application to Smash Universe

| Technique | Fit for SMASH combat | Reason |
|---|---|---|
| Heavy lag (WEIGHT 20) | No | The player must track spacing exactly in a fighter |
| Light vertical lag (WEIGHT_Y 3-5) only | Maybe, on landings | Softens jump bob without hiding horizontal spacing |
| Breathing bob on CameraOffset | No in combat; maybe in lobby/menus | Moves the aim point |
| Trauma shake on big hits | Yes, per A06 | Event-driven, decays |

Any change to the gameplay camera is owner-visible feel; propose, don't ship.

## Failure checklist

- [ ] Per-frame lerp without dt correction.
- [ ] Shift lock broken by a custom subject.
- [ ] Effect still active in first person.
- [ ] Camera lag on the horizontal axis in combat.
- [ ] Two systems writing CameraOffset.

## Sources and what was read

- DevForum tutorial (lead): "How to Add Weight to the Camera", https://devforum.roblox.com/t/1331996. Full first post read.
- DevForum tutorial (lead): "Creating Common Camera Effects", https://devforum.roblox.com/t/2184881. First post read.
- DevForum listings (leads): EZ Camera Shake v2 (https://devforum.roblox.com/t/4671745), SpringShaker (https://devforum.roblox.com/t/4379144), OU camera shake (https://devforum.roblox.com/t/4552402). Titles and stats only.

## Evidence limits

The dt correction is standard maths, not from the thread. No feel test was done.

## Next exercise

Prototype vertical-only lag at WEIGHT_Y 4 in a disposable place and compare jump-landing readability with and without it.

Related: [Track H index](INDEX.md) · [Camera handback](40%20Camera%20handback%20and%20safety%20rules.md) · [Procedural layers](28%20Procedural%20layers%20on%20top%20of%20clips.md) · [C34 springs and motion](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/34%20Springs%20and%20motion%20-%20Ripple%20and%20spr%20for%20UI%20and%20camera%20feel.md)
