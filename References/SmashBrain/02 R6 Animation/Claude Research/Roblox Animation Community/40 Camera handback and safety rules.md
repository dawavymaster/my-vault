---
title: "Camera handback and safety rules"
tags: [research, animation, roblox, camera, cutscene, track-h, claude-campaign]
date: 2026-10-25
---

# Camera handback and safety rules

**Purpose:** a rulebook for taking the camera from the player and giving it back, built from official Camera docs and the bugs community threads ran into.

## Mechanism (official, own words)

- With `CameraType = Scriptable`, default camera scripts stop moving the camera. All other types use `CameraSubject`, and several (Attach, Watch, Track, Follow) require a valid subject.
- `CameraSubject` cannot be set to nil; restore the default by setting it back to the local Humanoid.
- `Camera.Focus` tells the engine where to prioritise lighting and detail. It does **not** update itself in Scriptable mode; update it every frame with `RunService:BindToRenderStep` at `Enum.RenderPriority.Camera` priority.
- The camera is client-side: set it in a LocalScript (community threads remind that server scripts can't drive it; trigger via a remote).

## Community bugs and fixes

| Bug | Fix | Source |
|---|---|---|
| Camera spins fast during a cutscene with shift lock on | `Humanoid.AutoRotate = false` for the cutscene | 3630207 |
| Player can still look around during an animation | Scriptable + set CFrame every frame (Watch type was not enough) | 2185497 |
| Cutscene speed depends on FPS | Elapsed-time indexing, not `wait()` loops | 50470 reply, 1181691 |
| Camera weight breaks shift lock | Rotate root to camera look when mouse is locked | 1331996 |
| Streaming hides cutscene actors | Group assets in one Model with ModelStreamingMode Persistent/Atomic | 3178584 |
| End snaps to the pre-cutscene camera | (observed in tutorial code that restores the old CFrame) blend back instead | 1181691 |

## SMASH handback contract (proposal)

1. **Enter**: store CameraType, CameraSubject, FOV, AutoRotate; set Scriptable; AutoRotate false.
2. **Every frame**: set CFrame and Focus at RenderPriority.Camera (+1 if another binding exists at the same priority).
3. **Exit triggers**: clip Ended, death, reset, character removal, player leaving the arena. All exits run the same restore function.
4. **Restore**: tween from the last cutscene CFrame toward where the default camera will be (behind the hero) over 0.25-0.4 s, then restore CameraType Custom, subject, FOV 70 (or the stored value) and AutoRotate.
5. Never mouse-lock the player as a side effect.

## Failure checklist

- [ ] Restore runs only on the happy path.
- [ ] Focus not updated in Scriptable mode (lighting pops far from the action).
- [ ] AutoRotate left false after the cutscene.
- [ ] Hard snap back to gameplay camera.
- [ ] Camera driven from a server script.

## Sources and what was read

- Roblox Camera reference (CameraType, CameraSubject, Focus, CFrame): https://create.roblox.com/docs/reference/engine/classes/Camera. Read.
- Roblox CameraType enum: https://create.roblox.com/docs/reference/engine/enums/CameraType. Read.
- DevForum (leads): 3630207, 2185497, 50470, 1181691, 1331996, 3178584 (https://devforum.roblox.com/t/ID). Read.

## Evidence limits

The restore tween duration is a proposal.

## Next exercise

Kill the player halfway through a test cutscene and confirm every stored camera property is restored.

Related: [Track H index](INDEX.md) · [Route A](37%20Camera%20route%20A%20-%20frame%20export%20from%20Moon%20or%20Eclipse.md) · [FOV choices](41%20FOV%20choices%20for%20staging%20and%20punches.md) · [B31 one-shot camera versus cutting](../Acting%20Locomotion%20Cinematic%20Motion/31%20One-shot%20camera%20versus%20cutting%20for%20R6%20acting.md)
