---
title: "SmoothDamp and springs for follow and settle"
tags: [research, roblox, camera, spring, smoothing, claude-campaign, track-j]
date: 2026-10-25
---

# SmoothDamp and springs for follow and settle

**Purpose:** use spring-like smoothing (Roblox's `TweenService:SmoothDamp`, or a hand-written spring) for camera behaviour that *reacts* to moving targets, such as tracking a flying victim, settling after a whip, or blending back into gameplay. Keep it out of authored paths, where it causes lag.

## Mechanism (own words)

A **critically damped spring** moves a value toward a target as fast as possible without overshooting. It responds smoothly even when the target jumps or moves continuously. Roblox now exposes this directly:

`TweenService:SmoothDamp(current, target, velocity, smoothTime, maxSpeed?, dt?) → (newValue, newVelocity)`
- Works on **number, Vector2, Vector3 and CFrame**.
- `velocity` is state: feed the returned velocity back each call and initialise it to `0`, `Vector2.zero`, `Vector3.zero` or `CFrame.identity`.
- `smoothTime` is roughly the time to reach the target (smaller is snappier). The doc notes it won't be exactly at the target after that time.
- `maxSpeed` defaults to unlimited, and `dt` defaults to the engine's delta time.

An **underdamped** spring (overshoot and wobble) needs your own implementation. The TweenInfo and GetValue doc entries mention `Enum.EasingStyle.Spring` and `Bezier` and say both raise errors there. The EasingStyle enum page read here doesn't list them, so their status is unclear. Use Back or Elastic easing for tween overshoot.

Free-camera **"Stiffness"** in Roblox's freecam config is the same idea: high stiffness follows input tightly, and low stiffness eases in and out "for smoother, more cinematic motion".

## Where SMASH should use springs
| Use | Target | smoothTime (proposal) |
|---|---|---|
| Track a launched victim in a wide | victim HRP position (look-at point) | 0.12–0.2 s |
| Settle after a whip or impact | the authored end pose | 0.08–0.15 s |
| Handback blend (note 55) | the gameplay camera's pose | 0.25–0.4 s |
| Gameplay shoulder-camera follow | the character offset | as tuned in CityShoulderCamera |

## Where not to use them
- **Authored cutscene paths.** Smoothing an authored path makes the camera lag behind contacts. The owner's Spider197 lesson: heavy runtime smoothing (8 passes) dulled snappy strikes. Sample authored paths exactly (note 49) and smooth only *reactive look-at targets*.
- **On top of an already eased path** (double smoothing turns the move to mush).

## Sketch (untested)

```lua
local TweenService = game:GetService("TweenService")
local lookVel = Vector3.zero
local lookPos = target.Position
-- per frame (dt from BindToRenderStep):
lookPos, lookVel = TweenService:SmoothDamp(lookPos, victimRoot.Position, lookVel, 0.15, nil, dt)
camera.CFrame = CFrame.lookAt(authoredPos, lookPos)
```

## Failure checklist
- [ ] Velocity not fed back (the spring resets every frame and jitters).
- [ ] Smoothing the authored path (lag behind hits).
- [ ] Very large smoothTime on a fast victim (they leave the frame).
- [ ] Spring easing passed to TweenInfo (it errors).

## Sources (what was read)
- Roblox `TweenService.yaml` (SmoothDamp parameters and returns; GetValue errors for Bezier and Spring) and `TweenInfo.yaml` (constructor errors for Bezier and Spring) (official creator-docs source).
- Roblox "Free camera mode" (Speed and Stiffness settings): https://create.roblox.com/docs/workspace/camera/free-camera (official).
- Owner preferences (Spider197 smoothing lesson).

## Evidence limits
SmoothDamp's exact curve (time constant vs smoothTime) wasn't measured.

## Next exercise
Log SmoothDamp output for a step target (0 to 10) at smoothTime 0.15 in a test place to learn how long it takes to reach 95%. Record the number here.

Related: [Handing the camera back](55%20Handing%20the%20camera%20back%20to%20gameplay.md) · [Time-sampled camera tracks](49%20Time-sampled%20camera%20tracks%20with%20Lerp%20and%20easing.md) · [Eyeline targets in moving close-ups](../../Development%20Studies/Cinematography/Eyeline%20targets%20and%20headroom%20during%20moving%20close-ups.md) · [INDEX](INDEX.md)
