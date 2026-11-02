---
title: Camera shake with a trauma model
tags: [research, animation, camera, game-feel, combat, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Camera shake with a trauma model

**Purpose:** define one smooth, scalable way to add camera shake to R6 hits and slams that supports the animation instead of hiding it, and that never fights the player's own camera control.

## Mechanism

Squirrel Eiserloh's GDC 2016 talk *Math for Game Programmers: Juicing Your Cameras With Math* is the usual source for the **trauma** model, as reflected in several open implementations:

- Gameplay events *add* trauma (0–1). Trauma decays linearly over time.
- Visible shake = trauma raised to an exponent (usually 2), so small hits stay subtle and big hits are strong.
- Offsets come from **smooth noise** (Perlin), not from random numbers each frame. Random jitter looks like a rendering glitch; noise looks like a physical jolt.

The Bevy engine's official example of this model uses:

| Constant | Value |
|---|---|
| Decay | 0.5 trauma/s |
| Exponent | 2 |
| Maximum roll | 10° |
| Maximum offset | 20 px |
| Noise speed | 20 units/s (one noise cell about every 0.05 s) |
| Trauma per event | 0.4 |

A counterweight from God of War: Christian Wohlwend notes that its pulled-back camera **reduced** shake to keep multiple targets legible, and audio and animation carried the impact instead. Shake is seasoning, not the meal.

## R6 / Roblox translation

Roblox's default camera is player-controlled (SMASH rule: RMB rotates the normal Roblox way, no auto-follow). So shake must be an **additive offset applied after the camera module updates**, and removed every frame. Never write a persistent CFrame change, or the player's orbit will drift. A common pattern is a RenderStep bound at a priority after the camera:

```lua
-- ponytail: sketch only, not tested in SMASH; check the camera module's priority first
local shake = (trauma ^ 2)
local t = os.clock() * NOISE_SPEED
local roll  = math.noise(t, 0.0) * shake * MAX_ROLL
local yaw   = math.noise(t, 10.0) * shake * MAX_YAWPITCH
local pitch = math.noise(t, 20.0) * shake * MAX_YAWPITCH
camera.CFrame = camera.CFrame * CFrame.Angles(pitch, yaw, roll)
trauma = math.max(0, trauma - DECAY * dt)
```

Rotational shake reads stronger than translational shake in 3D and does not move the camera through walls. Proposed SMASH starting values, to be tuned in a playtest:

| Event | Trauma added | Notes |
|---|---|---|
| M1 1–3 (own hits) | 0.08–0.12 | Barely felt; most M1s should rely on hitstop and sound |
| Finisher / heavy | 0.25 | — |
| Ground slam landing | 0.35–0.45 | Pair with dust at the actual ground contact |
| G ultimate impact | 0.6 | Cinematics are directed separately |
| Being hit (victim's camera) | 0.1–0.2 | Never on a parry; that is the defender's clean success |

Use MAX_ROLL 3–4° and MAX_YAWPITCH 1.5–2° (smaller than Bevy's 2D 10°, because a 3D third-person camera magnifies angular shake), DECAY 1.5–2.0/s and NOISE_SPEED 18–25. Only the attacker's and victim's cameras shake. Distance-attenuate for nearby players or skip them.

**Ordering with hitstop:** start shake on the first freeze frame, so the frozen pose is still readable through low-amplitude noise. Peak trauma should hit as the freeze *releases*, when the body moves again.

## Failure checklist

- [ ] Shake written into the camera persistently (orbit drift).
- [ ] Random per-frame jitter instead of noise.
- [ ] Large shake on every M1: stacked trauma makes M1 strings nauseating. Clamp trauma to 1 and keep M1 additions tiny.
- [ ] Shake used to hide a weak pose or an air punch (the directive forbids compensating with shake).
- [ ] Shake during cutscenes that also move the camera on an authored path (two writers; layer it deliberately inside the cinematic system instead).
- [ ] Third-party players' cameras shaking from fights they are not part of.

## Sources and what was read

- [Bevy 2D screen shake example](https://bevy.org/examples/camera/2d-screen-shake/): read the constants and per-frame formula.
- The Eiserloh talk was identified through search results ([Game Developer listing](https://gamedeveloper.com/programming/video-sprucing-up-cameras-with-math)) and several implementations. The talk video itself was not watched.
- [PlayStation Blog roundup](https://blog.playstation.com/?p=370399): read Wohlwend on reduced shake and legibility.
- Owner camera rule in [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (RMB normal Roblox camera, no auto-follow).

## Evidence limits and next exercise

The values are scaled from a 2D example and are unverified on Roblox. The Lua is a sketch, not a tested implementation, and this pass changed no live code. **Exercise:** in an offline place, bind the sketch at a priority after the camera. Fire trauma 0.1, 0.25 and 0.45 and record 2-second clips. Confirm that the camera returns exactly to the player-controlled CFrame after decay (log the difference: under 0.001 studs).

Related: [Index](INDEX.md) · [Hitstop](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md) · [Aerial slam ledger](L4%20Pose%20ledger%20-%20aerial%20slam.md) · [Readability from the gameplay camera](27%20Readability%20from%20the%20gameplay%20camera.md)
