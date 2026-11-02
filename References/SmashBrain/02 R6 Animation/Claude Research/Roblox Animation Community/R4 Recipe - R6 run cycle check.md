---
title: "Recipe: R6 run cycle check"
tags: [research, animation, roblox, recipe, run, locomotion, track-h, claude-campaign]
date: 2026-10-25
---

# Recipe: R6 run cycle check

**Purpose:** a key-by-key R6 run cycle template for **cutscenes and NPCs**, plus a check procedure for any run. SMASH gameplay locomotion (BZ1 Movement Pack 322) is approved and must not be replaced.

## Template (30 fps, 18-frame cycle = 0.6 s, 2 steps)

| Frame | Phase | Right hip | Left hip | Root height vs standing | Torso pitch | Arms (R / L) |
|---|---|---|---|---|---|---|
| 0 | R contact | +30° (forward) | −35° | −0.27 | +15° | −45° / +45° |
| 2 | R support | +15° | −15° | −0.07 | +16° | −30° / +30° |
| 4 | R passing (pushing) | 0° | +20° (swinging forward) | 0.00 | +15° | 0° / 0° |
| 6 | Flight | −30° | +35° | +0.10 (airborne) | +14° | +40° / −40° |
| 9 | L contact (mirror of 0) | −35° | +30° | −0.27 | +15° | +45° / −45° |
| 11, 13, 15 | Mirrors of 2, 4, 6 | | | | | |
| 18 | = frame 0 | | | | | |

Signs: + means forward swing. Root height on support frames is **computed, not chosen**: it equals 2 × cos(θ_support) − 2 studs, so the planted rigid leg neither sinks nor floats (30° → −0.27; 15° → −0.07; 0° → 0). The consequence is honest but unusual: an R6 run is lowest at contact and highest at passing and flight, because a rigid leg cannot absorb like a knee. A "down" pose lower than contact would sink the foot. Sample sole height to confirm.

Easing: CubicV2 InOut on most keys; contact → down uses ease-out (absorb). Use the mirror tool for frames 9-15 and re-check the seam ([22](22%20Seamless%20loops%20and%20DidLoop.md)).

## Check procedure (any run)

1. Speed: does the clip's foot-plant speed match WalkSpeed? `AdjustSpeed(speed / authoredSpeed)` if not ([25](25%20R6%20run%20cycle%20lean%20and%20speed%20scaling.md)).
2. Lean: torso pitch 10-20°.
3. Flight: both soles above ground on the flight frames.
4. Sole drift during contact <0.05 stud/frame ([C4](C4%20Critique%20pattern%20-%20sliding%20feet%20and%20floating.md)).
5. Arms swing from the shoulder outside the torso silhouette.
6. Blend with walk: same priority, weights sum to 1.

## Failure checklist

- [ ] Template used to replace BZ1 gameplay locomotion.
- [ ] Contact root height not checked against sole sampling.
- [ ] No flight frames.
- [ ] Speed scaling missing.
- [ ] Mirror half not re-seamed.

## Sources and what was read

Assembled from notes 22, 24, 25, C4 and their sources (DevForum 1779706, 1835722, 2781799, 2226262, 1796563; YouTube ptqLrHx4MMM and Ltd-lpGAB78 descriptions).

## Evidence limits

All values are untested proposals.

## Next exercise

Key the template on a disposable R6 for an Aquaman cutscene run and sample sole positions at each contact frame.

Related: [Recipe catalog](R0%20R6%20animation%20recipes%20catalog.md) · [Track H index](INDEX.md) · [B19 walk and run personality](../Acting%20Locomotion%20Cinematic%20Motion/19%20Walk%20and%20run%20personality%20on%20the%20BZ1%20base.md)
