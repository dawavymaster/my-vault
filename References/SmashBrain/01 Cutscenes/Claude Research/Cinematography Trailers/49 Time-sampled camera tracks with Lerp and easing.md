---
title: "Time-sampled camera tracks with Lerp and easing"
tags: [research, roblox, camera, scripting, interpolation, claude-campaign, track-j]
date: 2026-10-25
---

# Time-sampled camera tracks with Lerp and easing

**Purpose:** a minimal, frame-rate-independent camera track player for SMASH cutscenes. Keys hold CFrame, FOV and easing; the camera is *sampled from time* every frame; cuts are explicit. It's an alternative to the animated-part rig (note 48) and to chains of tweens (note 50).

## Mechanism (own words)

Two approaches to moving a camera:
- **Incremental:** each frame, nudge the camera a little toward a target. This depends on frame rate and accumulates drift.
- **Sampled:** each frame, compute the camera pose *for the current time* from the keys. It's exact at any frame rate, can be scrubbed and seeked, and two clients agree.

Roblox gives you the pieces:
- `CFrame:Lerp(goal, alpha)` (linear position, slerp rotation);
- `TweenService:GetValue(alpha, EasingStyle, EasingDirection)`, which turns a linear 0 to 1 into an eased 0 to 1 using the same curves as tweens. It errors for the Bezier and Spring styles;
- `RunService:BindToRenderStep` for per-frame execution.

## Sketch (Luau, untested)

```lua
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

-- Keys are sorted by t (seconds on the cinematic clock), in STAGE space (relative to stageCF).
-- A key describes the segment from itself to the next key:
--   ease/dir: easing for that segment; hold=true: no interpolation (stepped key or "cut" to next key).
export type Key = { t: number, cf: CFrame, fov: number, focus: Vector3?, ease: Enum.EasingStyle?, dir: Enum.EasingDirection?, hold: boolean? }

local function sample(keys: {Key}, t: number): (CFrame, number, Vector3?)
	local first, last = keys[1], keys[#keys]
	if t <= first.t then return first.cf, first.fov, first.focus end
	if t >= last.t then return last.cf, last.fov, last.focus end
	for i = 1, #keys - 1 do
		local a, b = keys[i], keys[i + 1]
		if t < b.t then
			if a.hold then return a.cf, a.fov, a.focus end
			local u = (t - a.t) / (b.t - a.t)
			local e = TweenService:GetValue(u, a.ease or Enum.EasingStyle.Sine, a.dir or Enum.EasingDirection.InOut)
			local focus = (a.focus and b.focus) and a.focus:Lerp(b.focus, e) or a.focus
			return a.cf:Lerp(b.cf, e), a.fov + (b.fov - a.fov) * e, focus
		end
	end
	return last.cf, last.fov, last.focus
end

local function play(keys: {Key}, stageCF: CFrame, startTime: number, getNow: () -> number, onDone: () -> ())
	local camera = workspace.CurrentCamera
	camera.CameraType = Enum.CameraType.Scriptable
	local endT = keys[#keys].t
	RunService:BindToRenderStep("SmashCineCam", Enum.RenderPriority.Camera.Value + 1, function()
		local t = getNow() - startTime
		local cf, fov, focus = sample(keys, t)
		local world = stageCF * cf
		camera.CFrame = world
		camera.FieldOfView = math.clamp(fov, 2, 118)
		camera.Focus = focus and CFrame.new(stageCF * focus) or world
		if t >= endT then
			RunService:UnbindFromRenderStep("SmashCineCam")
			onDone()
		end
	end)
end
```

Notes:
- **Clock:** `getNow` can be `os.clock` for a single viewer, or `workspace:GetServerTimeNow()` with a server-sent `startTime` so every participant's cinematic is in phase (see the Knowledge note on cinematic synchronization).
- **A cut** is a key with `hold = true` followed by the next shot's first key at the cut time. The camera jumps cleanly.
- **Stage space:** keys are relative to `stageCF` (an arena anchor or remote set origin), so the same cutscene works anywhere.
- **Speed ramps** (note 9) replace `getNow() - startTime` with an accumulated `cineTime`.
- **Shake and FOV punches** are multiplied or added *after* sampling (note 16) and never stored.

## Limits of segment-by-segment Lerp
Easing each segment separately makes velocity drop to zero at every key with InOut easing, which is fine for "move, settle, move". A *continuous* glide through several keys needs a spline (note 53). Slerp takes the shortest arc, so keys more than 180° apart in yaw can spin the wrong way. Add an intermediate key.

## Failure checklist
- [ ] Incremental nudging instead of sampling (drift, frame-rate dependence).
- [ ] InOut easing on every key of a continuous move (visible stop-start "breathing").
- [ ] A yaw jump over 180° between keys (wrong-way spin).
- [ ] Bezier or Spring styles passed to GetValue (it errors).
- [ ] Bound and never unbound on an interrupted exit.

## Sources (what was read)
- Roblox creator-docs: `CFrame.yaml` (Lerp: linear position plus slerp), `TweenService.yaml` (GetValue clamps alpha to 0 to 1 and errors for Bezier and Spring; SmoothDamp), `TweenInfo.yaml` (constructor rejects Bezier and Spring), `RunService.yaml` (BindToRenderStep), `Camera.yaml` (Focus, CFrame guidance) (official).
- `Workspace:GetServerTimeNow` is a standard API, named here from prior knowledge. Its page wasn't re-read this session.

## Evidence limits
The code hasn't been run. Type annotations may need adjusting under `--!strict`.

## Next exercise
Put `sample()` in a test ModuleScript and run a TestEZ-style assertion in Studio: sample at t = key times returns exact key CFrames, and at the midpoint of a Linear segment returns `a:Lerp(b, 0.5)`.

Related: [Sampling camera motion from time](../../Development%20Studies/Cinematography/Sampling%20camera%20motion%20from%20time%20instead%20of%20frame%20count.md) · [Cinematic synchronization](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Cinematic%20synchronization%20with%20phase%20and%20cancellation.md) · [Spline camera paths](53%20Spline%20camera%20paths%20through%20many%20keys.md) · [INDEX](INDEX.md)
