---
title: "Camera route B: animated camera part"
tags: [research, animation, roblox, camera, cutscene, rigging, track-h, claude-campaign]
date: 2026-10-25
---

# Camera route B: animated camera part

**Purpose:** document the second community route: rig a part as a "camera bone" inside an animation, publish it as a normal AnimationTrack, and copy that part's CFrame to the camera each frame.

## Mechanism (own words)

Variants found:
- **Camera To Animation plugin** (50470, 2017): adds a Camera part to any rig so the native Animation Editor can key it; at runtime, copy the part's CFrame to the camera. The original playback loop used `wait(0.01)`; a reply pointed out this depends on frame rate and recommended RenderStepped with deltas.
- **Blender camera rig** (2847027, 2024): a base part joined by a Motor6D to a camera part, inside a model with an AnimationController and Animator. In Blender the camera bone gets Copy Location/Rotation constraints from a Blender camera, so you can frame with a real camera. Playback sets `CameraType = Scriptable` and copies the camera part's CFrame on RenderStepped.
- **Rig-welded camera part** (3630207, 2025 VFX artist): weld a part to the character's HRP, animate it like a limb in the same clip as the attack, add a part with the same name on the player at runtime, and copy its CFrame each frame. Use animation events to connect and disconnect. Disable AutoRotate to stop shift-lock spinning.

Strengths: the camera rides the same AnimationTrack as the actor, so sync is exact and replication is free.

Weaknesses (from the threads): a Motor6D carries no **FOV**, so FOV needs another channel; an extra joint is added to the character; with AJU on, joints become constraints; any priority or blending applied to the actor's track also blends the camera bone (a 0.1 s fade-in makes the camera swoop from its rest offset).

## Application to Smash Universe

- Good fit for short X/C/V camera accents that must lock to the attacker's body.
- Not ideal for G cinematics that need FOV changes and cuts; use [route A](37%20Camera%20route%20A%20-%20frame%20export%20from%20Moon%20or%20Eclipse.md).
- If used: the camera-bone track must play with fade 0 and at a priority no other track keys for that joint.

## Failure checklist

- [ ] Camera copied with a `wait()` loop.
- [ ] Track faded in, so the camera swoops.
- [ ] FOV expected from the bone.
- [ ] Camera part collides or is visible (CanCollide/Transparency).
- [ ] Copy loop left connected after the clip ends.

## Sources and what was read

- DevForum (leads): "Tutorial to Camera to Animation plugin", https://devforum.roblox.com/t/50470; "Blender roblox camera cutscene", https://devforum.roblox.com/t/2847027; "Serious Punch Recreation part 3", https://devforum.roblox.com/t/3630207. First posts and replies read.
- Roblox Camera reference (CameraType, CFrame): https://create.roblox.com/docs/reference/engine/classes/Camera. Read.

## Evidence limits

No rig was built; the Blender rig files linked in 2847027 were not downloaded.

## Next exercise

Compare route A and route B for the same 1.5 s X-move camera: count setup steps and check sync at the contact frame.

Related: [Track H index](INDEX.md) · [Route A frame export](37%20Camera%20route%20A%20-%20frame%20export%20from%20Moon%20or%20Eclipse.md) · [Camera handback](40%20Camera%20handback%20and%20safety%20rules.md) · [Blender routes](45%20Blender%20to%20Roblox%20animation%20routes.md)
