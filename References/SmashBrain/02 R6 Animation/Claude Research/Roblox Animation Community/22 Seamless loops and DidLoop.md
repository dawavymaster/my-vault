---
title: "Seamless loops and DidLoop"
tags: [research, animation, roblox, loops, track-h, claude-campaign]
date: 2026-10-25
---

# Seamless loops and DidLoop

**Purpose:** give exact rules for loops that don't pop on Roblox, including the community's "loop only part of a clip" problem.

## Mechanism (own words)

Official:
- A looped Roblox animation does **not** interpolate from the last key back to the first. Duplicate the first keys at the end (Animation Editor note).
- `AnimationTrack.Looped` defaults to the editor setting and can be changed at runtime; a change applies after the current cycle. Reverse playback loops too.
- `DidLoop` fires on the update after each completed cycle.

Community problems and answers:
- "Loop one part of an animation" (1283901): a poster wanted an equip motion that flows into a looping idle inside one clip. The answer was to split it into two clips (equip, idle loop) and remove unused joints from the overlay clip so it layers cleanly.
- An axe combo (2460670) needed the cycle to restart at a variable point ("0 → 1 → x") instead of the start, so the poster built a custom looping system that swings back to the first swing's start pose.
- Moon's "Looper" tool repeats keys to build walk cycles quickly (476330), and Moon/Eclipse "mirror" tools copy the left half of a cycle onto the right ([Moon hotkeys](46%20Moon%20Animator%202%20feature%20and%20hotkey%20map.md)).

## Exact loop recipe

1. Decide the period in frames at the authoring FPS (e.g. 60 frames at 30 fps = 2 s).
2. Key frame 0. Copy all joints' frame-0 keys to frame 60 exactly. Frame 60 is the loop seam.
3. For cycles with left/right halves (walk/run), make frame 30 the mirror of frame 0.
4. Make easing continuous across the seam: if frame 0 eases out of a slow pose, the last segment must ease into it.
5. Test: play at normal speed for 5+ cycles and watch the seam; scrub frames 58, 59, 0, 1, 2 and check that per-frame steps are similar on each side.

For "play once, then loop": two clips. Play the intro; on its `Ended` (or a marker at its last frame), play the loop with a short fade (0.05-0.1 s). Author the intro's last pose equal to the loop's first pose so the fade is invisible.

## Application to Smash Universe

- Combat stances, hover loops for flying heroes, and lobby idles all use this recipe. Flying-hero locomotion is owner-approved and stays unchanged; apply it only to new clips.
- Victory loops: use intro + loop split, so the emote plays its hit-the-pose moment once.

## Failure checklist

- [ ] Loop's last key not equal to its first.
- [ ] Easing discontinuous across the seam (a hitch each cycle).
- [ ] Intro and loop poses differ at the hand-off.
- [ ] Logic relying on DidLoop at the end of a non-looped track.

## Sources and what was read

- Roblox Animation Editor (loop note): https://create.roblox.com/docs/animation/editor. Read.
- Roblox reference, AnimationTrack (Looped, DidLoop): https://create.roblox.com/docs/reference/engine/classes/AnimationTrack. Read.
- DevForum (leads): 1283901 (https://devforum.roblox.com/t/1283901), 2460670 (https://devforum.roblox.com/t/2460670), 476330 (https://devforum.roblox.com/t/476330). Read.

## Evidence limits

No loop was built or measured.

## Next exercise

Build an intro + loop pair for a victory pose and check the hand-off frame at 0.25× speed.

Related: [Track H index](INDEX.md) · [Idle breathing](23%20Idle%20breathing%20on%20rigid%20R6.md) · [B25 idles without visible loops](../Acting%20Locomotion%20Cinematic%20Motion/25%20Idles%20that%20breathe%20without%20visible%20loops.md) · [Combat idle recipe](R1%20Recipe%20-%20combat%20idle%20breathing%20loop.md)
