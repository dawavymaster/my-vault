---
title: "RbxCameraShaker presets and a cutscene shake budget"
tags: [research, cinematography, camera-shake, anime, roblox, claude-campaign, track-j]
date: 2026-10-25
---

# RbxCameraShaker presets and a cutscene shake budget

**Purpose:** give cutscenes concrete shake numbers from a real Roblox module, plus a budget per beat, so cutscene shake matches gameplay shake. Track A note 06 already explains the trauma model for gameplay hits. This note adds the Roblox module's measured presets, the anime-style stepped shake, and the rules specific to cutscene cameras (telephoto scaling, rotation only, layering on authored paths).

## Mechanism (own words)

**Trauma model, recap only (see Track A 06 for the full version).** Squirrel Eiserloh's GDC 2016 talk "Juicing Your Cameras With Math", as implemented by engines that cite it:
- Gameplay *adds* trauma, a single number from 0 to 1 (a jab +0.15, a finisher +0.6). It is clamped at 1.
- Trauma decays linearly every second (around 0.9 to 1.0 per second in one implementation).
- The *visible* shake is `trauma^2` or `trauma^3`. Small hits barely move the camera and big ones are violent. Stacking several small hits doesn't add up to an explosion.
- The offset comes from **smooth noise** (Perlin or simplex), sampled over time at some frequency, not from random numbers each frame. Random-per-frame shake looks like jitter, while noise looks like a camera being knocked.
- **Prefer rotation over translation in 3D.** The Godot implementation defaults to maximum rotations of (3°, 3°, 2°) for pitch, yaw and roll at full trauma, and zero positional offset, because offset pushes the camera into geometry.
- Shake is applied as a correction *on top of* the authored camera, so it never accumulates into the shot path. Reduce Motion turns it off.

**Anime shake** is a drawn camera shake: a few frames of the whole image offset in big steps (on twos or threes), usually vertical for heavy landings and diagonal for punches, then a quick settle. It's choppy rather than smooth, and that's stylistic.

**Existing Roblox implementation: RbxCameraShaker** (Sleitnick, MIT, a port of Unity's EZ Camera Shake). It drives `math.noise` with a "roughness" (frequency) and "magnitude", with fade-in and fade-out times and separate position and rotation influence. Its presets (read from the source):

| Preset | Magnitude | Roughness | Fade in/out (s) | Pos influence | Rot influence | Meaning |
|---|---|---|---|---|---|---|
| Bump | 2.5 | 4 | 0.1 / 0.75 | 0.15 | 1,1,1 | one smooth knock |
| Explosion | 5 | 10 | 0 / 1.5 | 0.25 | 4,1,1 | intense, rough |
| Earthquake | 0.6 | 3.5 | 2 / 10 | 0.25 | 1,1,4 | sustained rumble |
| HandheldCamera | 1 | 0.25 | 5 / 10 | 0 | 1,0.5,0.5 | slow documentary drift |
| Vibration | 0.4 | 20 | 2 / 2 | 0,0.15,0 | 1.25,0,4 | engine buzz |

Rotation values are applied in degrees via `CFrame.Angles(rad(...))`, and the module binds at a chosen render priority (the README example uses Camera + 1).

## Application to Smash Universe
- **One shared trauma budget** for gameplay and cutscenes. `CityShoulderCamera` already shakes on `HeavyImpact` and `SniperRecoil`. Route those through a trauma value so cutscene hits feel related.
- Suggested cutscene trauma adds: light contact 0.12, heavy 0.3, finisher 0.6 to 0.8, ground-slam 0.7 plus a vertical anime step (2 frames down 0.25 studs, 2 frames up, settle).
- Rotation-only shake by default. Use positional shake only in wide shots where clipping is impossible.
- **Telephoto rule:** scale shake amplitude by `FOV/70`, because the same rotation on a long lens shakes the image far more.
- Comfort: provide a settings toggle that scales shake to 0 (accessibility).

## Layering shake on an authored cutscene camera (sketch, untested)

```lua
-- inside the cutscene's per-frame update, AFTER the authored pose is computed
local trauma = 0 -- add with addTrauma(x); clamp 0..1
local function addTrauma(x) trauma = math.min(1, trauma + x) end

local MAX_ROT = Vector3.new(3, 3, 2) -- degrees at full trauma (pitch, yaw, roll)
local FREQ = 14                       -- noise samples per second
local seed = math.random() * 1000

local function shakeOffset(t, fov)
	local s = trauma ^ 2 * (fov / 70)  -- telephoto scaling
	local function n(k) return math.noise(seed + k, t * FREQ) end -- -1..1 range, smooth
	return CFrame.Angles(math.rad(MAX_ROT.X * s * n(1)), math.rad(MAX_ROT.Y * s * n(2)), math.rad(MAX_ROT.Z * s * n(3)))
end

-- per frame:
-- trauma = math.max(0, trauma - dt * 1.0)
-- camera.CFrame = authoredCFrame(t) * shakeOffset(t, camera.FieldOfView)
```

The authored pose is recomputed from time every frame, and the shake is multiplied on afterwards and never stored, so it can't drift (see the Knowledge note on sampling camera motion from time).

## Failure checklist
- [ ] `math.random` offsets each frame (jitter, not shake).
- [ ] Shake added to the authored path so it accumulates (drift).
- [ ] Translation shake in a CU pushes the camera through a head or wall.
- [ ] Every hit at full trauma, so nothing stands out.
- [ ] Shake still running after handback (sustained shakes not stopped).

## Sources (what was read)
- RbxCameraShaker source and README (`CameraShakeInstance.lua`, `CameraShakePresets.lua`, `init.lua`, MIT license): https://github.com/Sleitnick/RbxCameraShaker (primary code).
- Strayspark Godot camera docs, "Noise and shake", describing the Eiserloh trauma model with defaults: https://www.strayspark.studio/docs/godot-camera-system/noise-and-shake (secondary implementation).
- Game Developer, "Video: Sprucing up cameras with math" (talk summary; free video at https://www.youtube.com/watch?v=tu-Qe66AvtY): https://www.gamedeveloper.com/programming/video-sprucing-up-cameras-with-math (secondary). The talk itself was not watched.
- [Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md) (vault), for the existing shake hooks.

## Evidence limits
The trauma constants come from an implementation citing the talk, not from the talk. Anime shake is described from general knowledge and the sampled frames, not from a primary source.

## Next exercise
Implement trauma on a test camera with rotation-only noise. Compare three hits at trauma^2 vs trauma^3 and pick SMASH's exponent.

Related: [Track A trauma model](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/06%20Camera%20shake%20with%20a%20trauma%20model.md) · [Dutch angles](12%20Dutch%20angles%20and%20how%20much%20roll.md) · [Hitstop freeze](19%20Hitstop%20freeze%20and%20held%20camera%20frames.md) · [INDEX](INDEX.md)
