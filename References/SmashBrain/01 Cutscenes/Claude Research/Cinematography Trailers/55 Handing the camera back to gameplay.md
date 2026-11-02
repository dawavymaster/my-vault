---
title: "Handing the camera back to gameplay"
tags: [research, roblox, camera, handback, scripting, claude-campaign, track-j]
date: 2026-10-25
---

# Handing the camera back to gameplay

**Purpose:** an exact restore-and-blend procedure for ending a SMASH cutscene, so the player regains control with the right camera, FOV, movement, UI and lighting, and without a visual pop.

## Mechanism (own words)

A cutscene borrows several pieces of state. Handback means **restoring each one** and **blending the view** so the switch isn't jarring. Restore what you saved, not hard-coded defaults. The community tutorial in note 48 restores WalkSpeed 16 and JumpPower 7.2, which would be wrong for SMASH's speed tiers and JumpPower 64.

### Snapshot at start (before the first cinematic frame)

| State | Where | Why |
|---|---|---|
| `Camera.CameraType`, `CameraSubject`, `FieldOfView`, `FieldOfViewMode`, `CFrame` | Camera | restore the gameplay camera exactly |
| Shoulder-camera internal state (yaw, pitch, zoom) | CityShoulderCamera (via its API or attributes) | resume the same orbit, not a reset |
| Humanoid `WalkSpeed`, `JumpPower`, `AutoRotate` | Humanoid | **better: don't touch them; ask the movement system for a lease** (SpeedPolicy135 owns speed) |
| Core GUI and ScreenGui visibility | StarterGui / PlayerGui | restore the HUD |
| Lighting values changed (ExposureCompensation, ColorCorrection) | Lighting | restore the arena look |
| Mouse lock or behaviour | UserInputService | SMASH uses camera lock (CameraLocked172) |

### Restore order at the end
1. **Composition handback** (note 30): the last authored shot already matches the shoulder camera's yaw, pitch and distance.
2. **Blend (0.25 to 0.4 s):** for a few frames, compute the gameplay camera's *target* pose (ask the shoulder camera for it without letting it write), then move from the last cinematic pose to it with `TweenService:SmoothDamp` on CFrame (note 51) or an eased Lerp. Blend FOV the same way.
3. **Release the lease.** The shoulder camera resumes writing at its priority. `CameraType = Custom` only if SMASH relies on default scripts; otherwise whatever CityShoulderCamera expects.
4. **Restore UI** (letterbox bars out, HUD in, note 57), **lighting**, and **movement** (release the movement lease).
5. **Unbind** all cinematic render-step bindings and **destroy** cinematic-only instances (doubles, sets, emitters, post effects).
6. **Set Focus** back to the character (default scripts do this automatically in Custom mode).

### Character respawned during the cutscene?
If the character died or respawned, the old Humanoid is gone. Restore `CameraSubject` to the *current* character's Humanoid (`player.Character`), not the saved reference. The Knowledge lease note flags returning to a removed character as a classic failure.

## Application to Smash Universe
- Use a **CinematicSession** object per playback that owns the snapshot and a single idempotent `finish(reason)` that runs the restore steps once, whether the cutscene completed, was interrupted (note 56) or aborted ("Arena changed").
- Players in SMASH regain control after the server's `CinematicUntil`. The client blend must finish *by* that time, so start it at `CinematicUntil − blendTime`.

## Failure checklist
- [ ] Hard-coded restore values.
- [ ] No blend, so the view jumps in one frame.
- [ ] The blend starts after control returns, so inputs are fighting the camera.
- [ ] CameraSubject set to a destroyed Humanoid.
- [ ] HUD, lighting or post effects left in cinematic state.
- [ ] finish() runs twice (double restore, flicker) or never.

## Sources (what was read)
- Roblox `Camera.yaml` (CameraType, CameraSubject, Focus behaviour in Scriptable vs default) and `TweenService.yaml` (SmoothDamp) (official creator-docs source).
- Community tutorial frames (note 48) showing the hard-coded restore anti-pattern (lead).
- Vault: [Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md), [Movement and speed tiers](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md), [Ultimates and cutscenes system](../../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [Camera ownership as a temporary lease](../../Development%20Studies/Cinematography/Camera%20ownership%20as%20a%20temporary%20lease.md).

## Evidence limits
SMASH's actual restore code wasn't read in this session, so this is a target contract, not an audit.

## Next exercise
Read-only audit of UltimateClient101 and CineRig122: list which of the snapshot rows they save and restore, and record the gaps in History/Open issues.

Related: [Landing the super back on the fight line](30%20Landing%20the%20super%20back%20on%20the%20fight%20line.md) · [Interruption and cleanup contract](56%20Interruption%20and%20cleanup%20contract.md) · [Shot exits and interruption](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/15%20Shot%20exits%20and%20interruption%20need%20explicit%20state%20outcomes.md) · [INDEX](INDEX.md)
