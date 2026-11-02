---
title: "Animated camera rig pattern and its gaps"
tags: [research, roblox, camera, scripting, community-pattern, critique, claude-campaign, track-j]
date: 2026-10-25
---

# Animated camera rig pattern and its gaps

**Purpose:** document the most common community way to play an animated camera in Roblox (an animated "camera part" in a rig, the Moon Animator / Animation Editor workflow) as observed in a popular tutorial, and list the production gaps SMASH must close.

## Observed pattern (frames inspected)
Source: "How To Make Cutscenes Like A Pro | Roblox Studio" by Ludius (vault copy `90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/Media/6D9T4iaQHAc/reference.mp4`, 569 s, about 196k views). Frames at 300 to 498 s were read at 960 px ([code frames](Media/Ludius%20camera%20rig%20tutorial%20code%20frames.jpg), [cleanup frames](Media/Ludius%20camera%20rig%20tutorial%20cleanup%20frames.jpg)).

Structure:
- `ReplicatedStorage.CinematicAnimations.Example1` holds an AnimPlayer module plus two Animation objects, **Hum** (character) and **Cam** (camera). A **CameraRig** model contains a `HumanoidRootPart` and a part named **Cam**, animated with an `AnimationController`/`Animator`.
- `PlayAnimation(char)`:
  1. Gets the character's Humanoid, Animator and HumanoidRootPart.
  2. **Freezes the player:** `WalkSpeed = 0`, `JumpPower = 0`, `AutoRotate = false`.
  3. Clones the CameraRig into workspace and `PivotTo(hrp.CFrame)`, so the camera animation is relative to the character.
  4. Adds a `WeldConstraint` from the character HRP to the rig HRP.
  5. `cam.CameraType = Scriptable`, then **`RunService.RenderStepped:Connect(function() cam.CFrame = camPart.CFrame end)`**.
  6. Loads both tracks and calls `humTrack:Play(0)` and `camTrack:Play(0)`.
  7. `task.wait(humTrack.Length)`.
  8. Cleanup: `camRig:Destroy()`, disconnect, `CameraType = Custom`, **`WalkSpeed = 16`, `JumpPower = 7.2`**, `AutoRotate = true`.

Why it's popular: the camera is keyed visually in the same animation editor as the body, in the same timeline, so it's in sync by construction.

## Gaps for production (SMASH)

| Gap | Risk | Fix |
|---|---|---|
| Hard-coded restore (`WalkSpeed = 16`, `JumpPower = 7.2`) | SMASH has speed tiers (Hulk walks at 13, Flash is faster) and JumpPower 64 in config, so the player is restored wrong | Snapshot the original values and restore those, or better, let the movement system own them through a lease |
| `task.wait(Length)` | Wrong if the track speed changes, loads late or is stopped | Wait on `track.Stopped` with a timeout, and drive from `TimePosition` |
| No interruption path | Death, reset, leaving or round end mid-cutscene leaves the camera Scriptable and the player frozen | Note 56 cleanup contract |
| `RenderStepped` | Superseded by PreRender, and no priority control | `BindToRenderStep` at Camera+1 (note 54) |
| No Focus update | Lights and detail lost away from the player | Set `cam.Focus = camPart.CFrame` each frame |
| No FOV track | All shots at 70 | Animate FOV through an attribute or NumberValue keyed in the rig, or a separate curve (note 52) |
| Welded to the moving HRP | If the character is moved by physics, the camera jitters | Anchor the rig at a fixed pivot captured at start |
| Animated camera part interpolation | Animation curves on a part may overshoot or slerp oddly across large rotations | Keep keys at most 90° apart and use curve-editor easing |
| Camera animation stored as a character-rig animation | Animation priority or blending can affect the Cam part | Give the CameraRig its own AnimationController with nothing else on it |

## Application to Smash Universe
SMASH's system uses per-hero Director modules and a CineRig122 kit ([Ultimates and cutscenes system](../../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md)). Before changing anything, read the current CineRig. If cameras come from Eclipse exports, the Eclipse camera contract in Plugin Training applies (known exact-FOV boundary failures and camera-parent drift in the bridge tests).

## Failure checklist
- [ ] Copying the tutorial's restore constants.
- [ ] Any exit path that doesn't restore CameraType, subject, FOV, movement and UI.
- [ ] Camera rig welded to a physics-driven body.
- [ ] Missing Focus updates.

## Sources
- Vault media frames as listed (community tutorial: a lead for common practice, not an authority).
- Roblox Camera docs (Focus, CameraType): https://create.roblox.com/docs/reference/engine/classes/Camera (official).
- Vault: [Movement and speed tiers](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md), [Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md).

## Evidence limits
Only the sampled frames were read, not the narration. The code may have more lines between the samples.

## Next exercise
Read SMASH's CineRig122 source (read-only) and tick each gap above as present or absent. Record the result in the vault before proposing changes.

Related: [Time-sampled camera tracks](49%20Time-sampled%20camera%20tracks%20with%20Lerp%20and%20easing.md) · [Interruption and cleanup contract](56%20Interruption%20and%20cleanup%20contract.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md) · [INDEX](INDEX.md)
