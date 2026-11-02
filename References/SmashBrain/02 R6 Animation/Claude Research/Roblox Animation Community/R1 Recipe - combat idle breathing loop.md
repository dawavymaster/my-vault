---
title: "Recipe: combat idle breathing loop"
tags: [research, animation, roblox, recipe, idle, r6, track-h, claude-campaign]
date: 2026-10-25
---

# Recipe: combat idle breathing loop

**Purpose:** a complete, numbered recipe for an R6 combat-stance idle loop that breathes without sliding feet or a visible seam. All values are proposals for review.

## Recipe (60 fps, period 120 frames = 2.0 s)

| Frame | RootJoint (torso) | Hips (both) | Neck | Shoulders | Root height |
|---|---|---|---|---|---|
| 0 | Pitch +4° (lean in, base stance) | Counter −4° | −2° (eyes level) | Guard pose | Base (bent-leg stance) |
| 30 | Pitch +5.5° | Counter −5.5° | −2.75° | +1° raise (breath in) | −0.02 stud |
| 60 | Pitch +4° | −4° | −2° | Guard | Base |
| 90 | Pitch +2.5° | Counter −2.5° | −1.25° | −1° | +0.02 stud |
| 120 | = frame 0 (copy) | = 0 | = 0 | = 0 | = 0 |

- **Offsets:** shift all shoulder keys +12 frames (0.2 s) and neck keys +9 frames (0.15 s) after building the table, then re-copy frame 0 to 120 per joint so each joint's loop seam still matches.
- **Easing:** CubicV2 InOut on every key (symmetric, so the [direction ambiguity](01%20PoseEasingDirection%20is%20not%20TweenService%20direction.md) can't flip it).
- **Hips:** the counter-rotation equals the torso pitch so the legs stay vertical ([idle note](23%20Idle%20breathing%20on%20rigid%20R6.md)).
- **Priority/weight:** Idle priority if standalone; if layered over BZ1 locomotion as a guard overlay, Action at weight 0.4-0.6 keying torso, neck and shoulders only, never hips ([per-joint priority](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md)).
- **Variants:** a 1-in-4 weighted variant (glance at the opponent, shoulder roll), same first and last pose.

## Application to Smash Universe

Each hero gets the same skeleton with personality changes: heavies (Battle Beast) period 2.4 s, larger pitch; speedsters period 1.6 s, smaller amplitudes; flying heroes keep their approved hover.

## Failure checklist

- [ ] Frame 120 differs from frame 0 on any joint.
- [ ] Offsets applied but seams not re-copied.
- [ ] Hips keyed in the moving-overlay version (legs fight locomotion).
- [ ] Amplitude large enough to hide attack startup.
- [ ] Root height bob on straight legs above 0.03 stud.

## Sources and what was read

Built from [23 Idle breathing](23%20Idle%20breathing%20on%20rigid%20R6.md), [22 Seamless loops](22%20Seamless%20loops%20and%20DidLoop.md), [12 Per-joint priority](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md) and their sources (DevForum 1325333, 887018; Roblox Animation Editor and AnimationPriority docs).

## Evidence limits

Untested values.

## Next exercise

Key this in an authorized Eclipse session on a disposable R6, review 10 cycles at normal speed from the gameplay camera, and sample sole height on frames 0, 30, 60 and 90.

Related: [Recipe catalog](R0%20R6%20animation%20recipes%20catalog.md) · [Track H index](INDEX.md) · [B25 idles](../Acting%20Locomotion%20Cinematic%20Motion/25%20Idles%20that%20breathe%20without%20visible%20loops.md)
