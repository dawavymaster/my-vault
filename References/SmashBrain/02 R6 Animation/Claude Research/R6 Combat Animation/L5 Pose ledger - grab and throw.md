---
title: "Pose ledger: grab and throw (paired)"
tags: [research, animation, r6, pose-ledger, grab, throw, paired]
date: 2026-10-25
status: worked-example-proposal
implementation: false
---

# Pose ledger: grab and throw (paired)

**Purpose:** a two-actor R6 plan for a grab and forward throw. It keeps both bodies in one shared spatial solve, respects the 0.35 s X/C/V hold cap and makes clear who owns the victim's root at each moment.

## Assumptions

- 60 fps.
- Reference proportions from Smash Mario: standing grab startup 6 f, forward throw 13 f of 27 total (ultimateframedata). These are shapes, not SMASH values.
- **Hold cap:** the X/C/V grab freeze lasts at most 0.35 s = 21 f (owner 2026-10-17). The drag stays, and control returns fast.
- The release applies the **approved knockback** only; a knockdown is allowed only if the move is a G ability.
- **Shared anchor:** during the hold, the victim's HRP is placed at `attackerHRP.CFrame * CFrame.new(0, 0, −2.2) * CFrame.Angles(0, π, 0)` (facing the attacker), server-owned ([two-actor solve](../../Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md)).

## Attacker

| F | t | Phase | Root (f, l, h) | Torso yaw / pitch | R arm | L arm | Legs | Event |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.000 | Guard | 0, 0, −0.10 | −15 / +5 | 45/−25 | 55/−20 | ±12 | — |
| 3 | 0.050 | Reach anticipation | −0.05, 0, −0.20 | −5 / +10 | 30/10 | 35/10 (hands open wide) | ±15 | `Telegraph` |
| 6 | 0.100 | **Grab active** | +0.40, 0, −0.18 | 0 / +15 | 85/−10 | 85/−10 | front +20, rear −20 | `Contact` (grab box) |
| 8 | 0.133 | Clamp (on confirm) | +0.35, 0, −0.15 | 0 / +10 | 80/−28 | 80/−28 (hands close on the victim's torso) | — | Server anchors the victim |
| 14 | 0.233 | Lift / control | +0.20, 0, −0.10 | +10 / +5 | 95/−25 | 95/−25 | — | — |
| 22 | 0.367 | Throw coil | +0.10, +0.10, −0.25 | +45 / 0 | 90/−20 | 90/−20 | Rear right loaded | — |
| 27 | 0.450 | Swing (hips lead at f25) | +0.20, 0, −0.20 | 0 / +10 | 90/0 | 85/−30 | Pivot on the front foot | `Release` warning |
| 29 | 0.483 | **Release** | +0.30, −0.10, −0.15 | −50 / +15 | 100/30 (fling) | 70/−10 | — | Victim's root handed back to physics with the approved impulse (hold f8–29 = 21 f ✓) |
| 33 | 0.550 | Follow-through | +0.30, −0.10, −0.15 | −60 / +12 | 95/40 | 60/0 | — | — |
| 45 | 0.750 | Recover | +0.05, 0, −0.10 | −15 / +5 | 45/−25 | 55/−20 | ±12 | `Recovered` |

## Victim

| F | Phase | Torso pitch / yaw | Head | Arms | Legs | Root owner |
|---|---|---|---|---|---|---|
| 6 | Grabbed (first flinch frame) | −10 / 0 | snap back 20 | out 30 (startled) | planted | Victim (physics) |
| 8 | Clamped | −12 / 0 | back 15 | pinned: pitch 20 / out −10 | heels drag | **Server anchor** |
| 14 | Lifted | −5 / 0 | struggle: ±5 yaw once, not jitter | 40 / 20 (pushing) | 15–25 off the ground, dangling | Anchor |
| 22 | Swung | +10 / −20 (pulled toward the coil) | toward the attacker | 30 / 30 | trailing −20 | Anchor |
| 29 | Released (launch pose) | −35 / 0 | back 30 | 80 / 60 flung | trail +25 | Physics, approved impulse |
| 29+ | Airborne → land | hit-reaction states ([note 20](20%20Knockback%20knockdown%20and%20get-up.md)) | — | — | — | Physics |

## Spatial checks

- At f8 the attacker's hands (arm end faces) must be within 0.15 studs of the victim's torso side faces. Measure in world space at that frame from the attacker and opponent cameras.
- During the anchor, the victim's feet either drag with visible dust or are lifted. They must never stand planted while the anchor moves (skating).
- Distance 2.2 studs: torso half-depth 0.5 + arm reach 1.5 at pitch 85 + 0.2 gap. Adjust per hero scale.

## Failure checklist

- [ ] Hold longer than 21 f (rule violation, except a named owner exception).
- [ ] The victim's root driven by both physics and the anchor (jitter).
- [ ] The victim's feet planted while dragged.
- [ ] Release with a knockdown on a non-G move.
- [ ] Hands visibly away from the victim at the clamp frame (air grab).
- [ ] Victim "struggle" authored as per-frame noise.

## Sources and what was read

- [Ultimateframedata Mario](https://ultimateframedata.com/mario) (grab/throw frames).
- [Game Watch report on Insomniac Spider-Man](https://game.watch.impress.co.jp/docs/news/1175860.html) (context-varied finishers and reactions near walls).
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (0.35 s cap, G-only knockdown), [Manon paired throws require one shared spatial plan](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/45%20Manon%20paired%20throws%20require%20one%20shared%20spatial%20plan.md).

## Evidence limits and next exercise

An unrendered proposal. The anchor offset assumes a standard-scale R6. **Exercise:** stage it with two offline dummies, log the hand-to-torso gap at f8 and the victim's foot drift during f8–29, and review at normal speed from both players' cameras.

Related: [Index](INDEX.md) · [Motion warping](22%20Motion%20warping%20and%20target%20alignment.md) · [Root motion](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md) · [Hit reaction ledger](L8%20Pose%20ledger%20-%20hit%20reaction%20and%20knockdown.md) · [Two-actor solve](../../Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md)
