---
title: "Render-step priority and camera conflicts"
tags: [research, roblox, camera, runservice, conflicts, claude-campaign, track-j]
date: 2026-10-25
---

# Render-step priority and camera conflicts

**Purpose:** prevent two scripts from fighting over the camera, which shows up as jitter, one-frame pops, or gameplay camera "leaking" into a cutscene. Set an explicit write order for SMASH.

## Mechanism (own words)

Every frame, before rendering, Roblox runs bound callbacks in **ascending priority**: Input (100), then Camera (200, the default camera scripts), then Character (300), and so on. If two bindings share a priority, their order is **random** each run (RunService docs). The final `Camera.CFrame` is whatever the *last* writer set before the frame is drawn.

Potential writers in SMASH:
1. Roblox default camera scripts (only when CameraType isn't Scriptable).
2. `CityShoulderCamera` (custom gameplay camera, which also adds shake on HeavyImpact and SniperRecoil).
3. The cutscene director's camera player (CineRig122 or a hero director).
4. Shake modules (RbxCameraShaker binds at a priority you choose, Camera + 1 in its example).
5. Spectate and menu cameras (lobby, hero menu).

Conflicts arise when (2) keeps writing during a cutscene, when a shake bound at a lower priority than the cutscene is overwritten (no shake visible), or when a shake bound at the same priority shows up on some frames and not others.

## SMASH write order (proposal)

| Priority | Writer | Rule |
|---|---|---|
| 200 (Camera) | default scripts | idle while Scriptable |
| 201 | CityShoulderCamera | **must check a "camera lease" flag and return early when a cinematic owns the camera** |
| 210 | Cinematic camera player | writes base CFrame, FOV and Focus from the sampled track |
| 220 | Cinematic shake and FOV punch layer | multiplies onto what 210 wrote (reads `camera.CFrame` and writes it back with the offset) |
| 2000 (Last) | debug overlays only | never write the camera |

Rules:
- One owner at a time. Use an explicit **lease** (acquire, renew, release) shared by the gameplay and cinematic cameras (the Knowledge note on camera ownership leases).
- **Unique binding names.** `BindToRenderStep` names must be unique per binding, and `UnbindFromRenderStep(name)` must run on every exit path.
- **Fast callbacks.** Rendering waits for bound code, so per-frame logic must be light: no `FindFirstChild` searches each frame, cached references only.
- Prefer one cinematic binding that calls the track sampler and shake layer in order, rather than many bindings.

## Diagnosing conflicts
- Log every writer's name and the resulting CFrame for a few frames during a cutscene. More than one writer means a conflict.
- A one-frame pop at cutscene start usually means the gameplay camera ran once more after the cinematic took Scriptable. Acquire the lease *before* the first cinematic frame.

## Failure checklist
- [ ] The gameplay camera keeps writing during cinematics.
- [ ] Shake at the same priority as the cinematic (random order).
- [ ] A binding name reused, so the old binding is silently replaced or never unbound.
- [ ] Heavy work in render step (frame drops during cutscenes).
- [ ] Spectate or menu camera activates mid-cutscene (lobby UI events).

## Sources (what was read)
- Roblox `RunService.yaml` (BindToRenderStep: priority semantics, default 100 and 200, random order on ties, choppy if slow, unbinding) and `RenderPriority.yaml` (official creator-docs source).
- Roblox tutorial "Control the user's camera" (binds a custom camera at Camera.Value + 1, after the default camera): https://create.roblox.com/docs/tutorials/use-case-tutorials/input-and-camera/control-the-users-camera (official).
- RbxCameraShaker README (render priority parameter): https://github.com/Sleitnick/RbxCameraShaker
- Vault: [Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md).

## Evidence limits
How CityShoulderCamera actually binds (priority, method) wasn't read in this session. That's needed before applying the table.

## Next exercise
Read CityShoulderCamera (read-only) and record its update method and priority in [Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md). Then check it against this table.

Related: [Camera ownership as a temporary lease](../../Development%20Studies/Cinematography/Camera%20ownership%20as%20a%20temporary%20lease.md) · [Roblox camera control fundamentals](47%20Roblox%20camera%20control%20fundamentals.md) · [Handing the camera back](55%20Handing%20the%20camera%20back%20to%20gameplay.md) · [INDEX](INDEX.md)
