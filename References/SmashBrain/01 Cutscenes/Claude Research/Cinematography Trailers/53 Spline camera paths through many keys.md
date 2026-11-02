---
title: "Spline camera paths through many keys"
tags: [research, roblox, camera, spline, interpolation, claude-campaign, track-j]
date: 2026-10-25
---

# Spline camera paths through many keys

**Purpose:** move a SMASH camera *continuously* through several keys (an orbit around a power-up, a flight following a speedster) without the stop-start "breathing" of per-segment easing, using a Catmull-Rom spline for position and a time-parameterised orientation.

## Mechanism (own words)

Per-segment Lerp with InOut easing (note 49) slows to zero at every key, which suits "move, then settle". For one fluid move through keys P0…Pn, you need a curve whose **velocity is continuous** at the keys. A **Catmull-Rom spline** passes through every key, and its tangent at each key comes from the neighbours. It's the standard choice for camera paths because you place the points the camera must hit, not abstract control handles.

Uniform Catmull-Rom between P1 and P2, with neighbours P0 and P3, at local parameter u ∈ [0, 1]:

```
pos(u) = 0.5 * ( (2*P1)
               + (-P0 + P2) * u
               + (2*P0 - 5*P1 + 4*P2 - P3) * u^2
               + (-P0 + 3*P1 - 3*P2 + P3) * u^3 )
```

Practical points:
- **Endpoints:** duplicate the first and last keys (P0 = P1 at the start, P3 = P2 at the end).
- **Uneven spacing:** uniform Catmull-Rom can overshoot or loop when keys are very unevenly spaced. Keep spacing roughly even, or use the centripetal variant (alpha = 0.5) for production.
- **Time vs distance:** u runs per segment, so long and short segments pass at different speeds unless key times are proportional to segment length. Assign key times by arc length, or apply one global easing to the overall progress and map it to segment and u.
- **Orientation:** don't spline rotations component-wise. Either (a) look at a separately splined **target point** with `CFrame.lookAt(pos, target)`, which is robust and intuitive for cinematics, or (b) slerp between key orientations with `CFrame:Lerp` on the rotation part, using the same eased u. Option (a) also avoids the roll problems that overhead paths cause, as long as the up vector is managed (the Knowledge note on unintended roll).

## Sketch (Luau, untested)

```lua
local function catmull(p0: Vector3, p1: Vector3, p2: Vector3, p3: Vector3, u: number): Vector3
	local u2, u3 = u * u, u * u * u
	return 0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u2 + (-p0 + 3 * p1 - 3 * p2 + p3) * u3)
end

-- pts: camera positions; tgts: look-at points; both {Vector3}, same length n >= 2
-- progress: 0..1 over the whole path (apply ONE easing to progress for a single smooth move)
local function samplePath(pts, tgts, progress)
	local n = #pts
	local f = math.clamp(progress, 0, 1) * (n - 1)
	local i = math.min(math.floor(f) + 1, n - 1)
	local u = f - (i - 1)
	local function at(list, k) return list[math.clamp(k, 1, n)] end
	local pos = catmull(at(pts, i - 1), at(pts, i), at(pts, i + 1), at(pts, i + 2), u)
	local tgt = catmull(at(tgts, i - 1), at(tgts, i), at(tgts, i + 1), at(tgts, i + 2), u)
	return CFrame.lookAt(pos, tgt)
end
```

Use: `camera.CFrame = stageCF * samplePath(pts, tgts, TweenService:GetValue(t / dur, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut))`. That gives one ease-in at the start, a continuous glide through every key, and one ease-out at the end.

## Application to Smash Universe
- **Orbits and fly-alongs** (Flash's continent sprint, Superman's flight, Doctor Strange's levitating reveal): 4 to 8 path keys with a separate look-at path that tracks the hero's chest.
- **Blender or Eclipse cameras:** if the camera comes from an export, it's already sampled per frame, and you only play it back. Use this spline only for camera paths authored in code.

## Failure checklist
- [ ] Very uneven key spacing (overshoot loops).
- [ ] Per-segment easing applied on top of the spline (it reintroduces stops).
- [ ] Rotation splined as Euler angles (gimbal flips).
- [ ] A look-at target passing through the camera position (undefined `lookAt`).
- [ ] Look vector near vertical with the default up vector (roll flip).

## Sources (what was read)
- Roblox `CFrame.yaml` (`lookAt`, `Lerp` slerp behaviour) and `TweenService.yaml` (GetValue) from the creator-docs source (official).
- The Catmull-Rom formula is standard computer-graphics material written from knowledge. No external page was read for it in this session.

## Evidence limits
The code hasn't been run. Check the formula in a unit test (below) before use.

## Next exercise
Unit test in a Studio ModuleScript: `catmull(p0, p1, p2, p3, 0) == p1` and `catmull(..., 1) == p2` for random points (within 1e-6), and that the numeric velocity is continuous across a key boundary.

Related: [Time-sampled camera tracks](49%20Time-sampled%20camera%20tracks%20with%20Lerp%20and%20easing.md) · [Avoiding unintended roll in overhead camera paths](../../Development%20Studies/Cinematography/Avoiding%20unintended%20roll%20in%20overhead%20camera%20paths.md) · [Camera clearance as a swept volume](../../Development%20Studies/Cinematography/Camera%20clearance%20as%20a%20swept%20volume%20problem.md) · [INDEX](INDEX.md)
