---
title: "Camera route A: frame export from Moon or Eclipse"
tags: [research, animation, roblox, camera, cutscene, track-h, claude-campaign]
date: 2026-10-25
---

# Camera route A: frame export from Moon or Eclipse

**Purpose:** document the most-used community route for animated cameras on Roblox: bake the camera to one CFrame per frame and play it back on the client. This is the route closest to Eclipse's camera tools and module exporter.

## Mechanism (own words)

From the most-viewed camera-animation tutorial (1181691, 61k views):
1. In Moon Animator, add a Camera to the project, select its CFrame track, place keys (the `+` key), and animate characters on the same timeline to sync.
2. Export: Moon writes a folder containing **one CFrame value per frame** at the animation FPS (60 by default).
3. Playback (LocalScript): set `Humanoid.AutoRotate = false` and `Camera.CameraType = Scriptable`; on each `RenderStepped(dt)` add `dt * 60` to a frame counter and set the camera to the value at `ceil(counter)`. When there's no next frame, disconnect, restore AutoRotate and CameraType = Custom.
4. **Gameplay cutscenes** (attack cameras): set Moon's camera **Reference Part** to the character's HumanoidRootPart and multiply at playback: `camera.CFrame = character.HumanoidRootPart.CFrame * frameCFrame`. The camera then follows the attacker anywhere in the map. A reply notes that for a two-player move you pass the attacker's root, not the local player's.

Related leads: Moon2Cutscene (3001411) and "Moon Animator 2 to in-game" (3178584) play whole Moon files, cameras included; a 2025 reply (3630207) says Moon can export the camera directly, making FOV and other effects easier than a camera-part rig.

Eclipse equivalents (from its official tutorial chapters and store page): Add camera, camera view (Ctrl+B), camera FOV, camera target, attach camera to part, camera shake, letterboxing, and a **Module Exporter** that converts animations and cutscenes to scriptable files ([Eclipse map](47%20Eclipse%20feature%20map%20from%20the%20official%20tutorial.md)).

## Exact playback rules for SMASH

| Rule | Value |
|---|---|
| Time source | Accumulate `dt`; index = `floor(t * fps) + 1`; interpolate between frames n and n+1 by the fractional part on high-refresh screens |
| Space | Store frames relative to an anchor (attacker HRP at cinematic start); multiply at playback |
| Anchor | Capture the anchor CFrame **once** at start. Multiplying by a live HRP every frame makes the camera shake with the actor's animation |
| FOV | Separate per-frame FOV track; never assume 70 |
| End | Hand back per [camera handback](40%20Camera%20handback%20and%20safety%20rules.md) |

The Studio Mastery engineering notes found animated-camera-parent drift and exact-FOV boundary failures in bridge experiments. Check those notes before trusting any export path.

## Failure checklist

- [ ] Frame index from a frame counter instead of elapsed time (speed depends on FPS).
- [ ] Live HRP multiply every frame (camera jitters with the body).
- [ ] FOV left at whatever it was.
- [ ] No handback on death or reset mid-cutscene.
- [ ] Camera folder stored where the client can't read it.

## Sources and what was read

- DevForum tutorial (lead): "Camera Animations for cutscenes and gameplay!", https://devforum.roblox.com/t/1181691. First post and replies read.
- DevForum resources (leads): https://devforum.roblox.com/t/3001411, https://devforum.roblox.com/t/3178584. Read.
- DevForum (lead): https://devforum.roblox.com/t/3630207. Read (Moon camera export reply).
- YouTube description: "Eclipse | Official Tutorial", https://www.youtube.com/watch?v=kBKwmw2hcSk. Full chapter list read; video not watched.
- Vault: [EP18 camera world transforms](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP18%20Camera%20world%20transforms%20and%20parent%20motion.md), [EP19 FOV conversion](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP19%20FOV%20conversion%20must%20preserve%20framing.md).

## Evidence limits

Eclipse's exported camera format was not inspected.

## Next exercise

Export a 2-second Eclipse camera move and record what the module exporter produces (per-frame CFrames? FOV? curves?).

Related: [Track H index](INDEX.md) · [Route B camera part](38%20Camera%20route%20B%20-%20animated%20camera%20part.md) · [Route C tweened shots](39%20Camera%20route%20C%20-%20tweened%20offset%20shots.md) · [Ultimate camera recipe](R6%20Recipe%20-%20ultimate%20camera%20punch-in.md)
