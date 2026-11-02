---
title: "Jump, fall and landing timing"
tags: [research, animation, roblox, jump, locomotion, track-h, claude-campaign]
date: 2026-10-25
---

# Jump, fall and landing timing

**Purpose:** record community answers on Roblox jump animations, which veteran animators admit they find hard, and fit them to the fact that Humanoid physics owns jump height.

## Mechanism (own words)

- A six-year animator (2692568) said their jumps always looked like "floating" and the timing felt wrong. After brute-forcing, they settled on: **full clip 1 s; start in the jump pose; peak at 0:15; copy that peak key to 1:00**, letting Roblox's fall state take over. The insight: the jump clip is a short take-off and hold, not a full arc, because the arc comes from physics.
- A 2020 guide (887018): tilt the body slightly forward and **do not move the character up** in the animation; the engine moves it. It names three fall styles: action (strongly forward, partly the run pose), cartoony (arms up, or tilted back with arms and legs forward) and realistic (slight forward lean, arms out to the sides, legs bent ready to land, head down).
- Critique (2815403): "make the starting jump look like a jump, not bending over". Anticipation must be a crouch-and-load, not a bow.
- Squash before a jump and stretch on take-off is Jespone's squash-and-stretch example (225752).

## Exact proposal for R6

| Phase | Clip | Frames at 30 fps | Pose |
|---|---|---|---|
| Take-off (Jump state) | jump | 0-15, hold to 30 | Root drop 0.2-0.3 stud for 3-4 frames (only if the jump is delayed by design), then extension: torso pitch −5° to −10° forward, arms up/back |
| Rise and apex | (physics) | — | Hold the extended pose |
| Fall | fall loop | 20-30 frame loop | One of the three styles; legs pre-bent (hips 20-30° forward) |
| Landing | separate short clip on Landed | 6-10 frames | Root drop 0.3-0.5 stud, hips counter-rotated, recover |

Roblox's default R6 jump starts instantly on the key press, so any authored crouch adds input lag. In gameplay, put the "squash" into the **landing**, not the take-off.

## Application to Smash Universe

- Flying heroes' locomotion is owner-approved and unchanged.
- Spider-Man's X Haymaker includes a jump-and-spin (owner, 2026-10-25). That is an authored attack with root motion ([root motion](33%20Root%20motion%20modules%20and%20HRP%20drift.md)), not the Humanoid jump state, and needs real height in the clip or a scripted impulse.
- Batman's glide starts from Space hold; the fall pose leading into it must hand off to the glide without a pop ([seamless loops](22%20Seamless%20loops%20and%20DidLoop.md) hand-off rule).

## Failure checklist

- [ ] Jump clip translates the root upward while physics also lifts it (double height or a sink on landing).
- [ ] Take-off crouch on the gameplay jump (input lag).
- [ ] Fall pose with straight legs (no landing preparation).
- [ ] "Bending over" anticipation instead of a load.

## Sources and what was read

- DevForum (lead): "Jump Animation Time", https://devforum.roblox.com/t/2692568. Read.
- DevForum (lead): "Game Design - Animations", https://devforum.roblox.com/t/887018. Read (Jumping).
- DevForum (lead): "Animation Feedback", https://devforum.roblox.com/t/2815403. Read.
- DevForum (lead): Jespone's guide, https://devforum.roblox.com/t/225752. Read.

## Evidence limits

Timings are a community heuristic plus proposals; no jump was tested.

## Next exercise

Make two landing clips (6 and 10 frames) and judge which keeps the character responsive when chaining a jump into M1.

Related: [Track H index](INDEX.md) · [B24 jumps and landings](../Acting%20Locomotion%20Cinematic%20Motion/24%20Jumps%20and%20landings%20as%20locomotion%20punctuation.md) · [Default Animate internals](26%20Default%20Animate%20script%20internals.md) · [A04 anticipation inside a responsive move](../R6%20Combat%20Animation/04%20Anticipation%20inside%20a%20responsive%20move.md)
