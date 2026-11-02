---
title: "Chaining hits: end pose becomes next anticipation"
tags: [research, animation, roblox, combat, combo, transitions, track-h, claude-campaign]
date: 2026-10-25
---

# Chaining hits: end pose becomes next anticipation

**Purpose:** fix the most specific combo critique found on the DevForum ("the uppercut starts like a regular punch, then randomly turns into an uppercut"), with a concrete chaining rule for separate Roblox clips.

## Mechanism (own words)

In thread 1044234, a reviewer noticed the second hit's opening frames looked like a straight punch before turning into an uppercut, and the transition into the kick was weak. Another reviewer posted a redrawn version. The cause is structural: each hit was authored as a separate clip that starts from a generic guard. When clip n+1 fades in, its first frames show "leaving guard toward a straight punch" before its real anticipation shape appears.

Roblox makes this worse: every new clip starts from its own frame 0, and the default 0.1 s fade blends from wherever the last clip ended into that frame 0. The procedural-animation tutorial (564782) calls this the "frame 0 problem": tracks must travel back to their first key before playing.

**Chaining rule:** author each hit so that its **frame 0 equals the previous hit's recovery pose at the earliest cancel frame**, and so that its first 2-3 frames already move in the direction of its own anticipation (down and back for an uppercut, outward for a hook).

## Exact implementation

| Element | Value |
|---|---|
| Cancel point on hit n | A `Cancel` marker at the first recovery frame where the next input is accepted |
| Hit n+1 frame 0 | Copy of hit n's pose at that marker |
| Fade into n+1 | 0.03 s (2 frames at 60 fps); longer fades re-introduce the generic in-between |
| If the input arrives late (after hit n has returned to guard) | Don't skip into n+1 with `TimePosition`. Author a short "from guard" variant of n+1, or accept the generic fade only for late inputs |
| Uppercut anticipation | Shoulder drops 20-30° and torso pitches back 5-10° within the first 3 frames |
| Hook anticipation | Torso yaws away 15-25° and the elbow-less arm swings out sideways first |

## Application to Smash Universe

- SMASH M1 strings are likely separate clips per hit. Without the chaining rule they will show exactly this critique.
- For heroes with weapon strings (lightsaber, shield, hammer) the rule also prevents the prop from passing through the body between clips.
- Pair this with [the M1 rules](29%20M1%20string%20community%20rules.md) and Track A's [L1 ledger](../R6%20Combat%20Animation/L1%20Pose%20ledger%20-%20jab%20chain.md).

## Failure checklist

- [ ] Hit n+1's first frames read as a different attack.
- [ ] Every hit starts from the same neutral guard.
- [ ] Default 0.1 s fade between hits.
- [ ] Weapon passes through the body during the hand-off.

## Sources and what was read

- DevForum critique (lead): "My fight animation", https://devforum.roblox.com/t/1044234. All replies read.
- DevForum tutorial (lead): "Procedural Animation: What it is and how to do it", https://devforum.roblox.com/t/564782. Read (frame 0 and blending).
- Roblox AnimationTrack (Play fade default 0.1 s): https://create.roblox.com/docs/reference/engine/classes/AnimationTrack. Read.

## Evidence limits

The redrawn version in the thread was not watched. Angles are proposals.

## Next exercise

Export hits 1 and 2 of one M1 string with and without the chaining rule; capture the hand-off at 60 fps and compare the first 6 frames of hit 2.

Related: [Track H index](INDEX.md) · [M1 string rules](29%20M1%20string%20community%20rules.md) · [Snap back at the end](C5%20Critique%20pattern%20-%20snap%20back%20at%20the%20end.md) · [Play/Stop behaviour](14%20Play%20Stop%20AdjustWeight%20AdjustSpeed%20exact%20behaviour.md)
