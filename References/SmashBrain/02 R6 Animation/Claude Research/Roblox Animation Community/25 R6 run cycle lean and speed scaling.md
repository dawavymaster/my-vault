---
title: "R6 run cycle lean and speed scaling"
tags: [research, animation, roblox, run, locomotion, track-h, claude-campaign]
date: 2026-10-25
---

# R6 run cycle lean and speed scaling

**Purpose:** explain why custom run animations on Roblox often don't speed up with WalkSpeed, how the community blends walk to run, and what makes an R6 run read as a run.

## Mechanism (own words)

**Speed scaling.** Community code quoted from the R6 default `Animate` LocalScript (2226262) shows its `onRunning(speed)` handler: when speed > 0.01 it plays "walk" with a 0.1 s fade, and **only if the current animation is the default walk asset** (id 180426354) does it call `setAnimationSpeed(speed / 14.5)`. Inference: a custom walk id replaced in that script will not scale with speed, which matches the unsolved 2022 thread 1796563 ("custom walk animation doesn't speed up with walkspeed"). The R15 script differs. The fix is to own the speed scaling: `track:AdjustSpeed(currentSpeed / authoredSpeed)`, where authoredSpeed is the WalkSpeed at which the clip's feet don't slide.

**Walk ↔ run blending.** Threads 1122745 and 2930941 ask how to blend smoothly. The answer that matches Roblox's design: play walk and run at the **same priority** and set weights that sum to 1 as speed changes (the default Animate script does this, per the 2021 runtime announcement). An EREBUS-style approach tweens weights non-linearly (quad/cubic) rather than linearly (1147558 reply).

**What reads as a run** (critiques and tutorials): forward lean (wave-1 note: 10-20°), a flight phase where both feet leave the ground, bigger arm pump, and a sprint variant with head movement. A widely viewed Moon tutorial claims a smooth R6 run in only 28 keys (ptqLrHx4MMM description), i.e. few, well-placed poses.

## Exact values (proposal)

| Parameter | Walk | Run |
|---|---|---|
| Torso forward lean (RootJoint pitch) | 0-5° | 10-20° |
| Hip swing | ±25-30° | ±40-55° |
| Arm swing | ±15-25° | ±35-60°, elbows impossible, so swing from shoulder |
| Root bob | From leg geometry: 2 × (1 − cos θ_contact), ≈0.19 stud at 25° | Lowest at contact; the flight phase lifts the root above the standing height, so derive it from the contact leg angle rather than a fixed number |
| Cycle at 30 fps | 30 frames (1 s) | 16-20 frames |
| Blend weight | w_run = clamp((speed − 12) / (22 − 12), 0, 1); w_walk = 1 − w_run | |

The 12 and 22 thresholds are placeholders; derive them from the clips' foot-slide-free speeds.

## Application to Smash Universe

The approved BZ1 Movement Pack 322 owns gameplay locomotion. Use this note to diagnose ("does the run scale with speed?", "do weights sum to 1?") and for cutscene runs, not to replace the pack.

## Failure checklist

- [ ] Custom run played through the default Animate script and expected to speed-scale.
- [ ] Walk and run at different priorities (no blend; a hard switch).
- [ ] Weights don't sum to 1 (50/50 mush or foot slide).
- [ ] Run without lean or flight phase.

## Sources and what was read

- DevForum (lead): "How to fix this R6 walk animation bug", https://devforum.roblox.com/t/2226262. Read (quoted Animate code).
- DevForum (leads): 1796563, 1122745, 2930941, 1147558 (https://devforum.roblox.com/t/ID). Read.
- Roblox staff announcement: https://devforum.roblox.com/t/1320674. Read (Animate script weight management).
- YouTube description: "How To Make Run Animations! - Moon Animator (OLD)", https://www.youtube.com/watch?v=ptqLrHx4MMM. Description read.

## Evidence limits

The Animate code is as quoted by a forum user in 2023; the current script was not opened. The speed-scaling inference is untested.

## Next exercise

Read the current R6 Animate script in a disposable place and confirm or refute the default-id check.

Related: [Track H index](INDEX.md) · [Default Animate internals](26%20Default%20Animate%20script%20internals.md) · [Walk checklist](24%20R6%20walk%20cycle%20critique%20checklist.md) · [Run recipe](R4%20Recipe%20-%20R6%20run%20cycle%20check.md)
