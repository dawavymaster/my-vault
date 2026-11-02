---
title: "Recipe: M1 strike over moving locomotion"
tags: [research, animation, roblox, recipe, m1, layering, track-h, claude-campaign]
date: 2026-10-25
---

# Recipe: M1 strike over moving locomotion

**Purpose:** a Roblox-specific recipe for a jab that plays while the character keeps running on the approved locomotion, without freezing the legs or popping the arms.

## Clip contract

| Item | Value |
|---|---|
| Joints keyed | Right Shoulder, Left Shoulder, Neck, RootJoint (yaw only, ≤20°) |
| Joints **not** keyed | Left Hip, Right Hip (locomotion keeps them) |
| Priority | Action2 |
| Weight | 1.0 |
| Authoring FPS | 60 |
| Length | 24 frames (0.4 s) |
| Play | `track:Play(0.03, 1, 1)` |
| Stop | Let it end; fade-out 0.1 s via natural end/Stop |
| Markers | `Hit` "1" at frame 9; `Vfx` "FistTrail,on" frame 6, "off" frame 12; `Cancel` "open" frame 13 |

## Pose timeline (60 fps; angles are forward-raise for shoulders, yaw for torso/neck)

| Frame | Phase | R Shoulder | L Shoulder | RootJoint yaw | Neck yaw |
|---|---|---|---|---|---|
| 0 | Guard (= stance first pose) | 35° | 40° | 0° | 0° |
| 5 | Anticipation | 25° (pull back) | 45° | −10° (load away) | +4° |
| 9 | Contact | 90° | 30° (pull to chin) | +15° | −8° (counter) |
| 11 | Hold (copy of 9) | 90° | 30° | +15° | −8° |
| 13 | Overshoot | 94° | 28° | +17° | −9° |
| 24 | Return (≈ guard) | 37° | 40° | +2° | −1° |

Spacing: frames 5 → 9 hand-made ease-in (per-frame steps ≈ 6°, 13°, 20°, 26° on the shoulder; total 65°); 9-11 Constant hold; 13 → 24 ease-out.

## Why each value

- Fade 0.03 s keeps the 4-frame anticipation intact ([Play/Stop](14%20Play%20Stop%20AdjustWeight%20AdjustSpeed%20exact%20behaviour.md)).
- No hip keys: per-joint evaluation leaves hips to Movement ([12](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md)).
- RootJoint yaw ≤20° so the running legs don't visibly disagree with the torso.
- Return within ~2° of guard prevents [snap back](C5%20Critique%20pattern%20-%20snap%20back%20at%20the%20end.md).

## Failure checklist

- [ ] Any hip key in the clip.
- [ ] Default 0.1 s fade-in.
- [ ] Marker names typed only in a cosmetic field.
- [ ] Contact frame not the largest per-frame step.
- [ ] Last frame far from the stance's first frame.

## Sources and what was read

Assembled from notes 05, 06, 12, 14, 16, C5 in this track and [L1 jab chain](../R6%20Combat%20Animation/L1%20Pose%20ledger%20-%20jab%20chain.md); official AnimationPriority and AnimationTrack docs.

## Evidence limits

Angle values are proposals on Track A's joint-axis conventions ([A01](../R6%20Combat%20Animation/01%20R6%20joint%20map%20and%20rotation%20axes.md)); convert to actual axis signs on the SMASH rig before keying.

## Next exercise

Author in Eclipse on a disposable R6, play over a looping run, and capture 60 fps video; check the legs never change while the jab plays.

Related: [Recipe catalog](R0%20R6%20animation%20recipes%20catalog.md) · [Track H index](INDEX.md) · [Four-hit string](R3%20Recipe%20-%20four-hit%20string%20with%20return%20to%20stance.md)
