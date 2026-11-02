---
title: "Idle breathing on rigid R6"
tags: [research, animation, roblox, idle, r6, track-h, claude-campaign]
date: 2026-10-25
---

# Idle breathing on rigid R6

**Purpose:** collect what Roblox viewers say about idles and turn it into exact R6 amplitudes and periods, complementing [B25](../Acting%20Locomotion%20Cinematic%20Motion/25%20Idles%20that%20breathe%20without%20visible%20loops.md) (which covers idle acting).

## Mechanism (own words)

R6 has no chest or spine joint. "Breathing" can only come from the RootJoint (torso pitch and a little height), the Neck, and small shoulder motion. Community critique of a 2021 idle (1325333, 16 replies) is consistent:
- **Too fast**: five separate replies said it looked stressed or panicked. Idle speed sets the mood.
- **Feet drag into the ground** and legs intersect the baseplate when the torso bobs.
- **Upper torso snaps** when it moves sideways (an easing or key-spacing hitch).
- **Add secondary idles**: switch occasionally to a different idle animation so the loop isn't obvious.
- A 2020 guide (887018) adds: a standing idle must be "an animation, not a pose", with limbs tilted slightly forward.

Official support for variants: the default Animate script picks between idle animations at random using `Weight` NumberValues. The chance of each is its weight divided by the total (docs example: weights 5 and 10 give 1/3 and 2/3).

## Exact starting values (proposal)

| Channel | Amplitude | Period | Offset |
|---|---|---|---|
| Root height (via RootJoint) | 0-0.03 stud on straight legs; up to 0.05 in a bent-leg combat stance | 3.0-4.0 s calm; 2.0 s combat-ready | 0 |
| Torso pitch | 1-2° | same period | 0 |
| Neck pitch (counter) | 1-1.5°, opposite to torso | same | +0.15 s lag |
| Shoulders (arms hanging) | 1-2° | same | +0.2 s lag |
| Hips | Counter-rotate the torso pitch so feet stay planted | same | 0 |

On R6 the legs hang from the Torso, so pitching the torso through the RootJoint swings both legs with it. Counter-rotating both hips by the opposite angle keeps the legs vertical and the soles planted; without it you get the "feet dragging into the ground" critique. Height is different: a straight rigid leg can't absorb a root drop, so any drop sinks the soles by the same amount (or slides them if the legs pitch, see [C4](C4%20Critique%20pattern%20-%20sliding%20feet%20and%20floating.md)). Keep the height bob at or below about 0.03 stud on straight-legged idles, or get the breath from torso pitch alone.

Combat-ready idles can be faster (2 s) because tension is the point, but the speed must be chosen, not accidental.

## Application to Smash Universe

- Lobby/Hall of Justice NPC idles: 3-4 s period plus a 1-in-4 weighted variant (look-around, stretch).
- In-fight stance: 2 s period, smaller amplitude, so it never hides startup frames of an attack ([A27](../R6%20Combat%20Animation/27%20Readability%20from%20the%20gameplay%20camera.md)).

## Failure checklist

- [ ] Period under 2 s on a calm idle ("stressed").
- [ ] Torso pitches without hip counter-rotation, or the root drops more than the legs can absorb (feet sink or slide).
- [ ] Single idle with no variants on an NPC seen for minutes.
- [ ] Sideways torso move with a snap at the turnaround.
- [ ] A static pose labelled as an idle.

## Sources and what was read

- DevForum (lead): "Idle Animation Feedback", https://devforum.roblox.com/t/1325333. First post and 15 replies read.
- DevForum (lead): "Game Design - Animations", https://devforum.roblox.com/t/887018. Read (Standing).
- Roblox Use animations, "Set animation weights": https://create.roblox.com/docs/animation/using. Read.

## Evidence limits

Amplitudes are proposals; the critiqued video was not watched.

## Next exercise

Make 2 s and 3.5 s versions of one stance idle; ask whether the 2 s one reads as "ready" or "stressed" from the gameplay camera.

Related: [Track H index](INDEX.md) · [Seamless loops](22%20Seamless%20loops%20and%20DidLoop.md) · [Combat idle recipe](R1%20Recipe%20-%20combat%20idle%20breathing%20loop.md) · [B10 moving holds](../Acting%20Locomotion%20Cinematic%20Motion/10%20Moving%20holds%20without%20twitch.md)
