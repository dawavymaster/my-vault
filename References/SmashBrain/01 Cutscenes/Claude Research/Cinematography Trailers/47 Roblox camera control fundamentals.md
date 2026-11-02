---
title: "Roblox camera control fundamentals"
tags: [research, roblox, camera, scripting, api, claude-campaign, track-j]
date: 2026-10-25
---

# Roblox camera control fundamentals

**Purpose:** the verified API facts every SMASH cutscene camera script relies on, read from the official creator-docs sources on 2026-10-25, so later notes don't repeat them or contradict them.

## Facts (official docs)

**Ownership**
- Each client has its own `Workspace.CurrentCamera`. Camera work is always client-side (LocalScripts).
- `Camera.CameraType` selects the default camera scripts' behaviour. With **`Scriptable`**, "the default camera scripts will not move or update the camera". The docs call this the simplest, recommended way to take control (the alternative is replacing the camera scripts entirely).
- `Enum.CameraType`: Fixed (0, stationary), Attach (1, moves and rotates with the subject at a fixed offset), Watch (2, stationary but turns to keep the subject centred), Track (3, moves with the subject without rotating), Follow (4, moves and rotates to keep the subject centred), **Custom (5, the default used by core scripts)**, **Scriptable (6, no default behaviour)**, Orbital (7, fixed Y, rotates around the player). Attach, Watch, Track and Follow need a valid `CameraSubject`.
- `Camera.CameraSubject`: what the default scripts follow, usually the Humanoid. Restoring gameplay means setting it back to the current character's Humanoid.

**Pose**
- `Camera.CFrame` sets position and orientation. `CFrame.lookAt(pos, target)` is the intuitive constructor. VR head transforms aren't in `CFrame`, so use `GetRenderCFrame()` for the true render pose.
- To animate smoothly, the docs suggest either **setting the CFrame every frame with `RunService:BindToRenderStep()` and `CFrame:Lerp()`**, or **a Tween on the camera's CFrame**.
- `CFrame:Lerp(goal, alpha)` interpolates position linearly and rotation by **slerp** (constant-speed rotation along the shortest arc).

**Lens**
- `Camera.FieldOfView`: vertical by default, **clamped 1 to 120, default 70**. Very low or high values are discouraged as disorienting. Suggested uses include narrowing for binoculars and widening for sprint.
- `Camera.FieldOfViewMode`: Vertical (default), Diagonal or MaxAxis. This decides which angle stays constant when the viewport resizes. `DiagonalFieldOfView` and `MaxAxisFieldOfView` exist and aren't replicated.
- `Camera.NearPlaneZ` and `ViewportSize` are read-only.

**Focus (important for cutscenes)**
- `Camera.Focus` tells the engine which area to prioritise for costly graphics work. Dynamic lights, for example, may not render far from the focus. The default scripts set it to follow the subject, but **it does not update automatically in Scriptable mode**. The docs say to update it every frame with `BindToRenderStep` at `Enum.RenderPriority.Camera`. A remote CineSet far from the player can therefore lose PointLight detail if Focus is left at the player.

**Scheduling**
- `RunService:BindToRenderStep(name, priority, fn)` runs `fn(deltaTime)` during the render step (client only). Default script priorities: **Input 100, Camera 200** (`Enum.RenderPriority`: First 0, Input 100, Camera 200, Character 300, Last 2000). Use `.Value` with the enum. Same-priority order is random. Slow code makes rendering choppy. Unbind with `UnbindFromRenderStep(name)`.
- `RunService.PreRender` replaces `RenderStepped` for new work.

**Helpers**
- `Camera:WorldToViewportPoint()` / `WorldToScreenPoint()` project world points (used for match-cut alignment and framing checks).
- `Camera:GetPartsObscuringTarget(castPoints, ignoreList)` finds occluders.
- `Camera:ZoomToExtents(cframe, size)` frames a bounding box.
- `Camera:Interpolate()` is **deprecated** (a linear tween of CFrame and Focus, Scriptable only). Don't use it in new code.

**Player-side settings (StarterPlayer):** CameraMaxZoomDistance and CameraMinZoomDistance, CameraMode (Classic or LockFirstPerson), DevCameraOcclusionMode (Zoom or Invisicam), and the movement modes.

## Application to Smash Universe
- Cutscene scripts take `Scriptable`, write `CFrame`, `FieldOfView` **and `Focus`** every frame, and restore everything on exit (note 55).
- SMASH's gameplay camera is a custom `CityShoulderCamera` ([Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md)). It probably also writes the camera every frame, so priority conflicts matter (note 54).

## Failure checklist
- [ ] Focus not updated in Scriptable mode (lights missing on remote sets).
- [ ] `Camera:Interpolate` used (deprecated).
- [ ] RenderStepped used in new code instead of PreRender or BindToRenderStep.
- [ ] Two bindings at the same priority writing the camera (random order).
- [ ] FOV set outside 1 to 120, or right at the edges.

## Sources (what was read)
- Roblox creator-docs source YAML (GitHub `Roblox/creator-docs`, main): `Camera.yaml` (CFrame, FieldOfView, FieldOfViewMode, Focus, Interpolate), `CameraType.yaml`, `RenderPriority.yaml`, `RunService.yaml` (BindToRenderStep, PreRender, RenderStepped), `CFrame.yaml` (Lerp), `FieldOfViewMode.yaml`. Published pages: https://create.roblox.com/docs/reference/engine/classes/Camera and https://create.roblox.com/docs/workspace/camera (official).

## Evidence limits
These are documentation facts. Engine behaviour wasn't tested in this session.

## Next exercise
In a test place, verify the Focus claim: put a PointLight on a remote set 2,000 studs away, look at it with Scriptable while Focus stays at the player, then set Focus to the set. Compare captures.

Related: [Camera ownership as a temporary lease](../../Development%20Studies/Cinematography/Camera%20ownership%20as%20a%20temporary%20lease.md) · [Render-step priority](54%20Render-step%20priority%20and%20camera%20conflicts.md) · [Handing the camera back](55%20Handing%20the%20camera%20back%20to%20gameplay.md) · [INDEX](INDEX.md)
