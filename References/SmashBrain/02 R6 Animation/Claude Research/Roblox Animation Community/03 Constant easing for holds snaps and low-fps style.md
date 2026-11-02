---
title: "Constant easing for holds, snaps and low-fps style"
tags: [research, animation, roblox, easing, stepped, track-h, claude-campaign]
date: 2026-10-25
---

# Constant easing for holds, snaps and low-fps style

**Purpose:** document how the Roblox community uses `Constant` easing, including the popular "low FPS / blocky" look (Phighting, Dingus), and where it belongs in SMASH.

## Mechanism (own words)

`PoseEasingStyle.Constant` removes interpolation. The pose holds its value until the next key, then jumps. The reference page notes that the side it snaps to follows the direction setting. In the Curve Editor the equivalent is `KeyInterpolationMode.Constant`.

The community "low FPS" recipe (DevForum 2800541, 15.7k views):
1. Animate normally in any tool.
2. Import into the native Animation Editor and set the frame rate to 30.
3. Add a key on every frame you want shown (fewer keys look choppier), select all keys and set easing to Constant (the poster calls it "None").

A reply gives a shortcut: change the editor frame rate, set every key to Constant, then tune by eye. In effect this turns smooth motion into stepped motion on a chosen grid, like animating "on twos" (15 drawings/s) or "on threes" (10/s).

## Application to Smash Universe

The owner wants fluid, elastic, whole-body motion for heroes (2026-10-25 Haymaker feedback). A global low-FPS conversion contradicts that. Constant is still useful in three narrow places:

| Use | Value | Why |
|---|---|---|
| Contact hold | 2 frames at 60 fps (0.033 s), Constant on every joint at contact | An exact freeze reads as impact |
| Anime impact accent | 1-3 Constant frames inside a G cinematic, never in M1 | A deliberate held drawing ([A09](../R6%20Combat%20Animation/09%20Stepped%20keys%20for%20accents%20only.md)) |
| Subtitles and camera cuts | Constant on camera CFrame keys at a cut | A cut must not interpolate across the gap |

Moon users already rely on Constant for subtitles: Moon subtitle tracks change on each key because they use constant easing (DevForum 476330 reply).

## Failure checklist

- [ ] Whole clip set to Constant to "look anime" (contradicts the owner's fluidity request).
- [ ] Constant hold placed while locomotion still moves the root (body freezes, feet slide).
- [ ] Camera cut keyed with interpolation (a visible swoop across the cut).
- [ ] Stepped section started with the default 0.1 s fade-in, which blends away the snap (see [Play/Stop defaults](14%20Play%20Stop%20AdjustWeight%20AdjustSpeed%20exact%20behaviour.md)).

## Sources and what was read

- DevForum tutorial (lead): "How to make Low FPS / Blocky Style Animation", https://devforum.roblox.com/t/2800541. Full post and all replies read.
- DevForum tutorial (lead): "Getting Started with Moon Animator 2 [Unofficial]", https://devforum.roblox.com/t/476330. Read, including the subtitle reply.
- Roblox reference, PoseEasingStyle and KeyInterpolationMode: https://create.roblox.com/docs/reference/engine/enums/PoseEasingStyle, https://create.roblox.com/docs/reference/engine/enums/KeyInterpolationMode. Read.

## Evidence limits

The showcase video in 2800541 was not watched. No Phighting or Dingus footage was reviewed.

## Next exercise

Make two versions of one jab: fully smooth, and smooth with a 2-frame Constant contact hold. Review both at normal speed from the gameplay camera and note which reads as harder.

Related: [Track H index](INDEX.md) · [Elastic and Bounce](04%20Elastic%20and%20Bounce%20on%20rigid%20R6.md) · [B26 stepped timing](../Acting%20Locomotion%20Cinematic%20Motion/26%20Stepped%20timing%20on%20twos%20and%20threes%20for%20R6.md) · [Recipe catalog](R0%20R6%20animation%20recipes%20catalog.md)
