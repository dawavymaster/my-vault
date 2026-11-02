---
title: "Critique patterns library"
tags: [research, animation, roblox, critique, review, library, track-h, claude-campaign]
date: 2026-10-25
---

# Critique patterns library

**Purpose:** a lookup table of the faults Roblox animators and viewers actually call out, each with its root cause, an R6 fix and a check Claude can run. Wave 1's [B33](../Acting%20Locomotion%20Cinematic%20Motion/33%20Roblox%20community%20critique%20patterns.md) had seven rows from five threads; this library extends it to 21 patterns from about 40 DevForum threads.

## How to use

1. Before showing the owner any animation, scan the "symptom" column against the clip at normal speed and at 0.25×.
2. For each hit, apply the fix and re-run the check.
3. Paraphrased community wording is kept so owner feedback can be matched to a row quickly.

## Library

| # | Symptom (community wording, paraphrased) | Root cause | R6 fix | Check | Threads |
|---|---|---|---|---|---|
| P1 | "Too fast, I can't tell what happened" / "too slow" | Even timing; no contrast | Anticipation ≥2× strike; strike 3-6 f at 60 fps; hold 2 f | Frame counts per phase | 773260, 1044234, 1063269, 1032790 → [C2](C2%20Critique%20pattern%20-%20too%20fast%20or%20too%20slow.md) |
| P2 | "Robotic", "too much linear", "stiff", "only the arms move" | Linear two-key segments; no torso | Easing or linear clusters; torso and head participate | Torso/neck key count > 0 in every action | 1322282, 1502126, 1835722, 747224 → [C3](C3%20Critique%20pattern%20-%20robotic%20linear%20stiff.md) |
| P3 | "Feet sliding", "not planted", "floats", "sinks into the ground" | Root moves without hip counter-rotation; rig or HipHeight issues | Hip counter-rotation; contact ledger; rig audit | Sole drift <0.05 stud/frame | 1053791, 1325333, 2079706, 2810812 → [C4](C4%20Critique%20pattern%20-%20sliding%20feet%20and%20floating.md) |
| P4 | "It just stops and snaps back to idle", "floats back to start" | No recovery to stance; fade-out does the return | Author the return; ease out the last key | Last pose ≈ next clip's first pose | 1523778, 1057538, 747224, 1322282 → [C5](C5%20Critique%20pattern%20-%20snap%20back%20at%20the%20end.md) |
| P5 | "Comes out of nowhere", "needs anticipation" | No load pose | Counter-movement before the action (1/3 of the move's time) | Anticipation silhouette differs from contact | 1044234, 880352 |
| P6 | "No impact", "slicing through butter", "no acceleration" | Peak speed not at contact; no hold; flipped easing direction | Fastest frame at contact; 2-frame hold; check [direction](01%20PoseEasingDirection%20is%20not%20TweenService%20direction.md) | Largest per-frame step is the one into contact | 2541312, 3630207 |
| P7 | "Weird poses", "arms don't bend like that" | Impossible joint angles; silhouettes unclear | Pose within R6 joint limits; strong line of action | Stills at extremes from the gameplay camera | 1044234, 2815403 |
| P8 | Weapon clips the arm; torso clipping; sword into the ground; legs through the baseplate | Grip through limb centre; no collision awareness | Grip at the arm's side face; check props against floor | Stills at every key from two angles | 2460670, 1523778, 1325333 |
| P9 | "The uppercut starts like a normal punch" | Each hit starts from generic guard | [Chaining rule](30%20Chaining%20hits%20-%20end%20pose%20becomes%20next%20anticipation.md) | First 3 frames of hit n+1 already move toward its own anticipation | 1044234 |
| P10 | Everything moves at once (twinning) | All joints keyed on the same frames | [Offset 1-4 frames per joint](07%20Twinning%20and%20offset%20keys%20per%20joint.md) | Dope sheet shows a diagonal stagger | 225752 |
| P11 | "Head twitches" / head static / not looking at the target | Head keyed with noise or not at all | Neck leads to the target 1 frame early, settles 3 frames late | Neck curve has one direction change per action | 1485842, 708728 |
| P12 | "Too calm for the situation" | No tension pose | Raised shoulders, guard, lowered root | Silhouette reads the situation as a still | B33 (1778632) |
| P13 | Weight implausible (one-handed greatsword, light hammer) | Timing and pose ignore mass | Weight-class multipliers; two-handed grips for heavy props | Recovery longer for heavier props | 1032790, 507636 |
| P14 | "Lies down like it's taking a nap" | Death without momentum | Drive from the impact point; gravity acceleration; limbs settle late | Fall accelerates frame to frame | 1087970, 2541312 |
| P15 | "Stop moving the camera, I can't see" / accessory hides the motion | Showcase camera competes with animation | Review on a still camera and a default avatar | Review capture uses a fixed camera | 1594734, 1057538, 1910609 |
| P16 | "That jump looks like bending over" | Load pose is a bow, not a crouch | Root drops, hips flex, torso stays upright-ish, arms back | Root drop ≥0.2 stud before take-off | 2815403, 880352 |
| P17 | Walk "looks like crouching" | Stride too long; root too low | Legs under the body; hip swing ±25-30° | Feet inside the silhouette at contact | 1779706 |
| P18 | Idle "looks stressed" | Period too short | 3-4 s calm, 2 s ready | Period measured | 1325333 |
| P19 | "Limbs suddenly jerk up sometimes" | IK or spline overshoot; missing keys | Inspect curves; key-list audit | One-frame steps ≤45° limb, ≤30° torso | 1339167, 53495 |
| P20 | "Sudden snapping at the end" / torso snaps sideways | Abrupt key with no ease; Euler flip | Ease the last segment; check rotation path | Step size into the last key | 1322282, 1325333 |
| P21 | "The quick reach back looks unneeded" | Secondary gesture too fast and unmotivated | Slow it, use both hands, or cut it | Every gesture has a reason | 1931850 |

## Failure checklist

- [ ] Clip shown to the owner without a library scan.
- [ ] Row matched but the check not re-run after the fix.
- [ ] Community wording treated as authority instead of a lead.

## Sources and what was read

All DevForum creations-feedback threads named above (https://devforum.roblox.com/t/ID), first posts and up to 15 replies each, fetched 2026-10-25; full list in the [sources ledger](S1%20Sources%20ledger%20and%20gaps.md). No attached video was watched.

## Evidence limits

The sample is mostly beginner work from 2019-2025, and critics are often beginners too. Rows are leads for checks, not verdicts.

## Next exercise

Score SMASH's current Haymaker candidate against all 21 rows and attach timestamps for each failure.

Related: [Track H index](INDEX.md) · [Veteran critique](49%20How%20veterans%20critique%20and%20how%20to%20filter%20noise.md) · [B33](../Acting%20Locomotion%20Cinematic%20Motion/33%20Roblox%20community%20critique%20patterns.md) · [F30 pre-ship visual checklist](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/30%20Pre-ship%20visual%20acceptance%20checklist.md) · [Prompt pack](P1%20Claude%20Roblox%20animation%20community%20prompt%20pack.md)
