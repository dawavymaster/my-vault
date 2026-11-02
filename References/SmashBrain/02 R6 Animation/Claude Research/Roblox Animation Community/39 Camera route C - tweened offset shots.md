---
title: "Camera route C: tweened offset shots"
tags: [research, animation, roblox, camera, tween, track-h, claude-campaign]
date: 2026-10-25
---

# Camera route C: tweened offset shots

**Purpose:** document the scripted-shot route: define each shot as a start and end offset from a character, and tween between them. It suits simple intros, victory shots and menus.

## Mechanism (own words)

From a 2022 tutorial (1629318):
- A shot is `{InitialOffset: CFrame, EndOffset: CFrame, TweenInfo, Delay}`; a scene is an array of shots.
- Capture offsets in Studio: put a dummy in place, position the editor camera, then run `print(dummy.PrimaryPart.CFrame:ToObjectSpace(workspace.CurrentCamera.CFrame))` in the command bar and paste the CFrame.
- Playback: `camera.CFrame = root.CFrame * offset` while tweening a CFrameValue (or the camera itself) from start to end with TweenService.
- The author advises against "correcting" offsets to perfect symmetry; a slight imperfection looks more natural.
- To look at a target: `CFrame.lookAt(origin, target)` (not a method on an existing CFrame).
- Running the same shot list on another player's root is easier than editing per-shot roots.

Official notes: `Camera:Interpolate` exists but the docs advise TweenService instead, since it is more reliable and offers easing styles. Remember that TweenService's `EasingDirection` is the standard meaning, unlike pose easing ([note 01](01%20PoseEasingDirection%20is%20not%20TweenService%20direction.md)).

A 2026 plugin, Cutscene Cinematics (4369035, lead), records camera points with cut transitions, cut delay and FOV as attributes, and plays them with a module.

## Exact shot vocabulary for SMASH (proposal)

| Shot | Offset idea | TweenInfo |
|---|---|---|
| Hero intro push-in | From 12 studs front, 2 up → 6 studs front, 1 up | 1.2 s, Sine, Out |
| Victory orbit | Yaw 30° around the hero at 8 studs | 2.0 s, Quad, InOut |
| Ultimate reveal | Low angle 3 studs front, 0.5 up, looking up | 0.6 s, Quart, Out; FOV 70 → 55 |

Cuts between shots: set the next shot's InitialOffset instantly (no tween); a cut must not interpolate.

## Failure checklist

- [ ] Camera:Interpolate used in new code.
- [ ] Shots tween through walls (no occlusion check on start/end).
- [ ] Offsets captured from a dummy with different proportions.
- [ ] Cut implemented as a fast tween (a swoop).
- [ ] Pose easing words reused for tween easing without saying which.

## Sources and what was read

- DevForum tutorial (lead): "How to Create Camera Cutscenes", https://devforum.roblox.com/t/1629318. First post and replies read.
- Roblox Camera reference (Interpolate, CFrame): https://create.roblox.com/docs/reference/engine/classes/Camera. Read.
- DevForum resource (lead): "Cutscene Cinematics", https://devforum.roblox.com/t/4369035. First post read.

## Evidence limits

Shot values are proposals for review in Studio from the actual cameras.

## Next exercise

Capture offsets for the three shots on a SMASH hero dummy and review them as stills from each start and end frame.

Related: [Track H index](INDEX.md) · [Route A](37%20Camera%20route%20A%20-%20frame%20export%20from%20Moon%20or%20Eclipse.md) · [FOV choices](41%20FOV%20choices%20for%20staging%20and%20punches.md) · [B34 hero intro beat sheet](../Acting%20Locomotion%20Cinematic%20Motion/34%20Beat%20sheet%20hero%20intro%20pose.md)
