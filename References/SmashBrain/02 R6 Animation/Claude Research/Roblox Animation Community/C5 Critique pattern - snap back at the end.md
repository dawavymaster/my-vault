---
title: "Critique pattern: snap back at the end"
tags: [research, animation, roblox, critique, transitions, track-h, claude-campaign]
date: 2026-10-25
---

# Critique pattern: snap back at the end

**Purpose:** fix the Roblox-specific fault where an action ends abruptly and the character linear-snaps (or floats) back to its idle, which game players see on every attack.

## Evidence (own words, leads)

| Thread | Said |
|---|---|
| 1523778 | "When the animation comes to a halt it just stops", causing a linear snap back to the default idle, a low-quality look. Fix: ease the ending key (InOut) |
| 1057538 | After the attack the character should return to its original stance |
| 747224 | At the end the dummy "floats back to the start position"; needs more movement there |
| 773260 | "The return is basic" (two reviewers) |
| 1322282 | "The sudden snapping at the end can be improved" |
| 295828 | Second backflip ends with the character sliding back to its spot; animate walking back instead |

## Mechanism (own words)

When an action track stops, Roblox fades its weight to 0 over the fade time (default 0.1 s), and lower tracks (idle, locomotion) take over. If the action's last pose is far from the idle pose, that 0.1 s fade **is** the return motion: a linear blend of every joint over 6 frames at 60 fps. It reads as a snap, and if the root moved during the action, the body floats back ([root motion](33%20Root%20motion%20modules%20and%20HRP%20drift.md)).

So the return must be authored: the action clip ends in, or very close to, the pose the next track starts in.

## Exact rules

| Rule | Value |
|---|---|
| Last key of an action | Within ~5° per joint of the stance/idle first pose |
| Final segment | Ease out (decelerate) over 8-16 frames at 60 fps |
| Fade-out on Stop | 0.1-0.15 s once the poses match (the fade then hides only a tiny difference) |
| Root offset at end | 0 relative to HRP, or handled by root motion |
| Combo finisher | Return to stance inside recovery, then the owner's 1.1 s post-string pause holds a readable pose |

## Application to Smash Universe

Every SMASH M1, X/C/V and hit reaction ends somewhere and hands back to BZ1 locomotion. Matching the end pose to the locomotion stance is the cheapest single quality gain in combat feel, and it is invisible when right.

## Failure checklist

- [ ] Last pose far from stance; the fade does the return.
- [ ] Root offset left at the end of the clip.
- [ ] Final key with linear spacing into a stop.
- [ ] Fade-out increased to 0.5 s to hide a pose mismatch (mushy).

## Sources and what was read

DevForum (leads): 1523778, 1057538, 747224, 773260, 1322282, 295828 (https://devforum.roblox.com/t/ID). Replies read. Roblox AnimationTrack Stop/fade behaviour: https://create.roblox.com/docs/reference/engine/classes/AnimationTrack.

## Evidence limits

The 5° threshold is a proposal.

## Next exercise

Measure the per-joint angle difference between each SMASH M1 clip's last frame and the stance's first frame.

Related: [Track H index](INDEX.md) · [Critique library](C1%20Critique%20patterns%20library.md) · [Chaining hits](30%20Chaining%20hits%20-%20end%20pose%20becomes%20next%20anticipation.md) · [Play/Stop behaviour](14%20Play%20Stop%20AdjustWeight%20AdjustSpeed%20exact%20behaviour.md)
