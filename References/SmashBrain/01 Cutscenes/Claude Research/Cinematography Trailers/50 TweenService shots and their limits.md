---
title: "TweenService shots and their limits"
tags: [research, roblox, camera, tween, scripting, claude-campaign, track-j]
date: 2026-10-25
---

# TweenService shots and their limits

**Purpose:** say when tweening the camera is fine for SMASH (single simple moves, UI-adjacent transitions) and when it isn't (synced multi-shot cutscenes).

## Mechanism (own words)

The docs show tweening the camera's CFrame directly: `TweenService:Create(camera, TweenInfo.new(2), {CFrame = target}):Play()`. The BrawlDev advanced scripting tutorial (vault copy `FhCNvyuZ-mE`, frames read at 560 to 940 s) uses the same idea between two placed parts: `camera.CameraType = "Scriptable"` and then a tween to `endPart.CFrame` over 2 s.

TweenInfo facts: `TweenInfo.new(time = 1, easingStyle = Quad, easingDirection = Out, repeatCount = 0, reverses = false, delayTime = 0)`. Properties can't be written after creation. Bezier and Spring styles raise an error in this constructor. EasingStyle options include Linear, Sine, Back (overshoots then settles), Quad, Cubic, Quart, Quint, Exponential (sharpest), Circular, Bounce and Elastic.

**Good for:**
- one move per shot (a push-in, a reveal tilt);
- FOV punches and returns (tween `FieldOfView` with Back easing);
- quick UI-synced transitions (letterbox bars in and out, note 57).

**Weak for:**
- **Sync:** a tween runs on its own clock from `:Play()`. If the animation track started a frame late, they drift. There's no shared master time and no seek.
- **Chains:** sequencing via `Completed:Wait()` adds a frame or more of gap per link, which accumulates over 20+ shots in a 40-second cutscene.
- **Compound moves:** a tween targets fixed end values. You can't follow a moving actor or add shake underneath without fighting the tween (it overwrites CFrame every frame).
- **Interruption:** every live tween must be cancelled on exit. Forgotten tweens keep writing the camera after handback.

## Rule for SMASH
- Use **one master clock with sampled tracks** (note 49) for the camera's main path.
- Tweens are allowed for *separate* properties that nothing else writes (UI bars, a post-processing intensity), or for very short standalone moments outside a cutscene.
- Never have a tween and a render-step binding writing `Camera.CFrame` at the same time.

## Failure checklist
- [ ] Chain of `Completed:Wait()` tweens for a whole cutscene (drift and gaps).
- [ ] Tween on CFrame while a shake binding also writes CFrame (they fight, causing jitter).
- [ ] Tweens not cancelled on interruption.
- [ ] `CameraType` set by string ("Scriptable"). It works, but enums are typo-safe and typed.

## Sources (what was read)
- Roblox `Camera.yaml` (CFrame tween example) and `TweenInfo.yaml`, `EasingStyle.yaml` (official).
- BrawlDev, "Camera Manipulation (Spectate & Cutscenes) – Roblox Advanced Scripting #32 (2025)" (vault copy `90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/Media/FhCNvyuZ-mE/reference.mp4`), sampled frames (community tutorial, a lead). [Frames](Media/BrawlDev%20camera%20tween%20tutorial%20frames.jpg).

## Evidence limits
The drift magnitude from chained tweens wasn't measured.

## Next exercise
Measure it: chain 20 tweens of 0.5 s in a test place, log `os.clock()` at each Completed, and compare against the ideal 10.0 s.

Related: [Time-sampled camera tracks](49%20Time-sampled%20camera%20tracks%20with%20Lerp%20and%20easing.md) · [FOV curves](52%20FOV%20curves%20punch%20breathe%20and%20ramp.md) · [Render-step priority](54%20Render-step%20priority%20and%20camera%20conflicts.md) · [INDEX](INDEX.md)
