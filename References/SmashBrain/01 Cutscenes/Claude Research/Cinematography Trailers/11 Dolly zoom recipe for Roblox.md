---
title: "Dolly zoom recipe for Roblox"
tags: [research, cinematography, dolly-zoom, fov, claude-campaign, track-j]
date: 2026-10-25
---

# Dolly zoom recipe for Roblox

**Purpose:** give an exact formula for the "vertigo" shot, where the subject stays the same size while the background stretches or collapses. It's a strong one-off device for realisation and power-up moments.

## Mechanism (own words)

A dolly zoom moves the camera toward or away from the subject while changing FOV in the opposite direction. The subject's screen size stays constant, but perspective changes, so the background appears to rush away (dolly in plus widen) or loom forward (dolly out plus narrow). StudioBinder notes it's also called a "zolly" or "vertigo effect" after Hitchcock. Its uses include unease, a spatial warp, a supernatural force (*The Quick and the Dead* pairs it with a Dutch angle) and a recurring motif (*Fellowship of the Ring*).

**Exact relation:** the subject's frame height is `H = 2·d·tan(FOV/2)`. To keep the subject at constant screen size, `d·tan(FOV/2)` must stay constant:

```
k = d0 * tan(rad(FOV0)/2)          -- compute once at shot start
FOV(t) = 2 * deg(atan(k / d(t)))   -- each frame, from current distance d(t)
```

Example: an MS (H = 3.4) at FOV 30 starts at d = 6.34 studs, so k = 1.70. Dollying in to d = 2.0 gives FOV = 2·atan(1.70/2.0) = 80.7°. The hero stays waist-up while the background explodes outward.

Roblox clamps FOV to 1 to 120, so `k/d` must stay below tan(60°) ≈ 1.73. The Directed Production bridge tests found exact 1° and 120° boundaries failed after floating-point evaluation, so stay inside roughly 2 to 118.

## Application to Smash Universe
- **Doctor Strange, the moment time freezes:** dolly in plus widen, so the world "recedes" from him.
- **Hulk sees the meteor:** dolly out plus narrow, so the sky and meteor loom while Hulk stays MS.
- Duration 0.8 to 1.6 s with Sine InOut easing on distance; compute FOV every frame from distance (don't tween FOV separately, because two easings break the constant size).
- Use it once per cutscene at most. It's a signature device, not texture.

## Failure checklist
- [ ] FOV and distance tweened independently, so the subject pulses in size.
- [ ] Target FOV outside about 2 to 118, giving a clamp pop.
- [ ] The subject moves during the shot, which breaks the illusion (keep them nearly still).
- [ ] Background lacks depth cues (an empty skybox), so nothing visibly warps. Put structures in the mid and far ground.
- [ ] Used on gameplay cameras, which risks motion sickness.

## Sources (what was read)
- StudioBinder "Dolly zoom / vertigo effect" (definition, direction choices, *Vertigo*, *Quick and the Dead*, *Fellowship* examples): https://www.studiobinder.com/blog/best-dolly-zoom-vertigo-effect/ (secondary).
- Roblox FieldOfView clamp of 1 to 120: https://create.roblox.com/docs/reference/engine/classes/Camera (official).
- FOV boundary failure: vault, Directed Production Expansion INDEX (Blender bridge checks).

## Evidence limits
The formula is exact geometry. The aesthetic durations are proposals.

## Next exercise
Implement the formula in a test LocalScript on a dummy against a city backdrop. Verify that the subject's screen height varies under 1% across the move using `WorldToViewportPoint` on head and feet.

Related: [Roblox FOV as a lens kit](02%20Roblox%20FOV%20as%20a%20lens%20kit.md) · [FOV curves](52%20FOV%20curves%20punch%20breathe%20and%20ramp.md) · [Dutch angles](12%20Dutch%20angles%20and%20how%20much%20roll.md) · [INDEX](INDEX.md)
