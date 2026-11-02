---
title: "FOV curves punch breathe and ramp"
tags: [research, roblox, camera, fov, curves, claude-campaign, track-j]
date: 2026-10-25
---

# FOV curves punch breathe and ramp

**Purpose:** a small vocabulary of field-of-view curves for SMASH shots, with shapes, durations and easing, implemented as layers over a base FOV.

## Mechanism (own words)

FOV can change for four reasons, and each has a distinct curve shape:

| Curve | Shape | Typical numbers (60 fps) | Easing | Meaning |
|---|---|---|---|---|
| **Lens choice** | constant per shot | 18–70 (note 02) | — | the shot's "lens" |
| **Breathe** | very slow drift | ±1.5–3° over the whole shot | Sine InOut | living camera, subtle tension |
| **Ramp** | slow monotonic change | 50→35 over 2–4 s | Quad or Sine Out | a creeping zoom: realisation or dread |
| **Smash zoom** | fast monotonic change | 50→18 in 4–6 frames | Exponential or Quint Out | slam attention (note 17) |
| **Punch** | fast out, spring back | +8° (finisher +14°) in 2 frames, return in 10–14 | out: Linear, back: Back Out | impact force (note 17) |
| **Dolly-zoom coupling** | computed from distance | `2·atan(k/d)` | follows the distance easing | vertigo (note 11) |
| **Sprint widen** | sustained offset | +5–10° while fast | Sine | speed (Roblox docs suggest it) |

**Layering:** `FOV(t) = clamp(base(t) + breathe(t) + punch(t), 2, 118)`, where `base(t)` comes from the shot track (note 49). Additive layers never fight each other, and a punch works on any lens. The exception is the dolly zoom, where base FOV is *derived* from distance, so punches should be skipped during it.

**Perceptual notes:**
- Changes of 1° to 2° at FOV 70 are hard to notice. At FOV 20 the same change is about 7% magnification and clearly visible. Scale breathe and punch amplitudes by `base/70` so they *feel* the same on every lens.
- FOV changes on phones (note 58) are amplified horizontally by wide aspect ratios.

## Application to Smash Universe
- Each shot row in the shot list (note 43) carries `FOV base` plus optional `ramp`, `breathe` or `punch` tags.
- Restore the gameplay FOV on handback (CityShoulderCamera's FOV, or the default 70 if it doesn't set one). Snapshot it at cutscene start.
- **Gameplay echo:** a quarter-strength punch on heavy M1 enders links gameplay to cutscenes (needs owner approval as a gameplay change).

## Failure checklist
- [ ] Punches set as absolute values, so they snap the lens back to 70.
- [ ] Breathe on every shot, so the whole cutscene wobbles.
- [ ] FOV at exactly 1 or 120 (boundary failures noted in earlier bridge tests).
- [ ] Gameplay FOV not restored.

## Sources (what was read)
- Roblox `Camera.yaml` FieldOfView entry (1 to 120 clamp, default 70, binoculars and sprint suggestions) and `EasingStyle.yaml` (official).
- Vault: Directed Production Expansion INDEX (FOV boundary failures at exactly 1° and 120°).

## Evidence limits
Amplitude numbers are proposals. The perceptual thresholds are estimates, not measured with players.

## Next exercise
Implement the additive FOV stack on a test camera and capture the same 3-second shot with breathe at ±0, ±2 and ±4. Pick the subtle value.

Related: [Smash zoom and FOV punch](17%20Smash%20zoom%20and%20FOV%20punch.md) · [Dolly zoom recipe](11%20Dolly%20zoom%20recipe%20for%20Roblox.md) · [Roblox FOV as a lens kit](02%20Roblox%20FOV%20as%20a%20lens%20kit.md) · [INDEX](INDEX.md)
