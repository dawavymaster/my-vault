---
title: "R6 animation recipes catalog"
tags: [research, animation, roblox, recipes, r6, catalog, track-h, claude-campaign]
date: 2026-10-25
---

# R6 animation recipes catalog

**Purpose:** one place to find a ready recipe for a common SMASH animation job on Roblox, with the exact playback contract (priority, weight, fade, markers, FPS) next to the pose plan. Detailed recipes have their own notes; short ones are complete here. All values are proposals until keyed and reviewed in the real game.

## Detailed recipes

| Recipe | Use | Contract summary |
|---|---|---|
| [R1 Combat idle breathing loop](R1%20Recipe%20-%20combat%20idle%20breathing%20loop.md) | In-fight stance | 120 f at 60 fps, Idle (or Action 0.5 overlay), CubicV2 InOut, seam copy |
| [R2 M1 strike over moving locomotion](R2%20Recipe%20-%20M1%20strike%20over%20moving%20locomotion.md) | Jab while running | Action2, no hip keys, fade 0.03, contact f9 |
| [R3 Four-hit string with return to stance](R3%20Recipe%20-%20four-hit%20string%20with%20return%20to%20stance.md) | M1 string | Chained clips, cancel markers, 1.1 s post-string pause |
| [R4 R6 run cycle check](R4%20Recipe%20-%20R6%20run%20cycle%20check.md) | Cutscene/NPC run | 18 f at 30 fps, root height from leg geometry |
| [R5 Dash strike with root motion](R5%20Recipe%20-%20dash%20strike%20with%20root%20motion.md) | Lunges, dashes | In-place clip + scripted HRP curve, 6 studs |
| [R6 Ultimate camera punch-in](R6%20Recipe%20-%20ultimate%20camera%20punch-in.md) | G camera | Frame export, FOV track, handback |
| [R7 Paired grab playback](R7%20Recipe%20-%20paired%20grab%20playback.md) | X/C/V grabs | Action4 both, fade 0, ≤0.35 s hold |
| [R8 Hit reaction overlay on a moving victim](R8%20Recipe%20-%20hit%20reaction%20overlay%20on%20a%20moving%20victim.md) | Victim flinch | Action3, no hips, fade 0, 15 f |

## Short recipes (complete here)

**S-a. Contact hold.** At the contact frame, duplicate every joint's key 2 frames later (60 fps) and set the first to Constant. Fade-in of the clip ≤0.05 s. ([03](03%20Constant%20easing%20for%20holds%20snaps%20and%20low-fps%20style.md))

**S-b. Hand-made ease-in into contact.** For a 90° swing over 6 frames, key 0, 2.5, 10, 22.5, 40, 62.5, 90° with Linear. ([06](06%20Linear%20keys%20as%20hand-made%20easing.md))

**S-c. Joint stagger.** Around a main pose at frame C: hips C−4, RootJoint C−3, neck C−1, striking shoulder C, off shoulder C+2, neck settle C+3. ([07](07%20Twinning%20and%20offset%20keys%20per%20joint.md))

**S-d. Seamless loop.** Copy frame 0 to the last frame for every joint after all offsets; mirror half-cycles for walk/run. ([22](22%20Seamless%20loops%20and%20DidLoop.md))

**S-e. Intro + loop victory.** Two clips; intro's last pose = loop's first pose; start the loop on the intro's Ended with fade 0.05 s. ([22](22%20Seamless%20loops%20and%20DidLoop.md))

**S-f. Dual-track hitstop.** On hit confirm: `AdjustSpeed(0)` on attacker and victim tracks, hold their root velocities, resume both with `AdjustSpeed(1)` after 2-3 frames (M1) or 4-6 (heavy). ([35](35%20Runtime%20slow%20motion%20and%20hitstop.md))

**S-g. Stance overlay while moving.** Action, weight 0.4-0.6, keys torso/neck/shoulders only, fade in 0.08 s. ([12](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md))

**S-h. Suppress without flash.** `AdjustWeight(0.0001)` instead of Stop for tracks that return within a few seconds; restore with `AdjustWeight(1, 0.1)`. ([15](15%20Suppress%20with%20tiny%20weight%20instead%20of%20Stop.md))

**S-i. Landing.** Separate 6-10 frame clip on Landed; root drop computed from the leg angles you pose (rigid legs), ease-out recovery; no take-off crouch on the gameplay jump. ([27](27%20Jump%20fall%20and%20landing%20timing.md))

**S-j. Speed-matched walk.** `track:AdjustSpeed(currentSpeed / authoredSpeed)` every movement update; authoredSpeed is the slide-free speed of the clip. ([25](25%20R6%20run%20cycle%20lean%20and%20speed%20scaling.md))

**S-k. Ragdoll handoff.** Play 6-10 drive frames, disable joints, call `Animator:ApplyJointVelocities(motors)`, enable ragdoll constraints (G knockdown/death only). ([34](34%20Hit%20reactions%20deaths%20and%20ragdoll%20handoff.md))

**S-l. Tweened intro shot.** Capture offsets with `root.CFrame:ToObjectSpace(camera.CFrame)`; tween 1.2 s Sine Out (tween enum meaning); cut by setting, never tweening. ([39](39%20Camera%20route%20C%20-%20tweened%20offset%20shots.md))

## Failure checklist (for any recipe)

- [ ] Recipe values used without stating FPS.
- [ ] Pose numbers applied without converting to the SMASH rig's axis signs.
- [ ] Recipe treated as approved motion without normal-speed review.
- [ ] BZ1 locomotion altered by a recipe.

## Sources and what was read

Each recipe cites its source notes, which cite DevForum threads and Roblox docs.

## Evidence limits

No recipe was executed in this track.

## Next exercise

Pick R2 and S-f and build them together in one disposable place as the first runtime witness of this catalog.

Related: [Track H index](INDEX.md) · [Critique library](C1%20Critique%20patterns%20library.md) · [Prompt pack](P1%20Claude%20Roblox%20animation%20community%20prompt%20pack.md) · [A ledgers](../R6%20Combat%20Animation/INDEX.md)
