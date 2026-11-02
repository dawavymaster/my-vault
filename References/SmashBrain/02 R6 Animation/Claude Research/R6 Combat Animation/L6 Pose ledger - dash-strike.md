---
title: "Pose ledger: dash-strike"
tags: [research, animation, r6, pose-ledger, dash, lunge]
date: 2026-10-25
status: worked-example-proposal
implementation: false
---

# Pose ledger: dash-strike

**Purpose:** an R6 dash into a straight punch. Physics or gameplay code carries the travel, the body sells the push and stop, and the feet never skate.

## Assumptions

- 60 fps; 36 f total (0.6 s).
- Gameplay moves the HRP about 8 studs during f4–15, on an eased curve: slow start, fastest at f8–12, braking f13–16 ([root motion](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md)).
- Target alignment (turn ≤12°/f, capped at 60°) during startup only ([warping](22%20Motion%20warping%20and%20target%20alignment.md)).
- Owner dash rule: each hero keeps its own dash look; there is no generic afterimage/ring/streak. The existing Q dash clips last 0.34 s.
- **Travel is a low hop:** feet leave the ground during the fastest travel, so planted feet cannot skate.

| F | t | Phase | Root h offset | Torso yaw / pitch | R arm | L arm | R leg / L leg | HRP motion | Event |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.000 | Guard | −0.10 | −15 / +5 | 45/−25 | 55/−20 | −12 / +12 | Still | — |
| 3 | 0.050 | Push load | −0.25 | −20 / +25 (lean into the direction) | −20/10 (chambered at the hip) | 50/−20 | −35 (drive leg) / +20 | Still | `Telegraph`; dust at the rear foot at f4 |
| 5 | 0.083 | Launch | −0.05 | −20 / +35 | −25/10 | 60/−25 | −45 / +40 (both off the ground) | Accelerating | `FootPlant` off |
| 10 | 0.167 | Glide (stretched line) | 0 | −20 / +35 | −25/10 | 65/−25 | −40 / +35 | Fastest | Hero's own dash VFX only |
| 14 | 0.233 | Front-foot catch | −0.20 | −22 / +20 | −25/15 | 60/−25 | −30 / +30 | Braking | `FootPlant L`; planned skid 0.5 studs with dust |
| 15 | 0.250 | Release | −0.20 | +5 / +18 | 60/−5 | 40/−15 | −30 / +30 | Near stop | `Release` |
| 17 | 0.283 | **Contact** | −0.18 | +35 / +15 | 92/−3 | 25/−10 (pull) | −28 / +30 | Stopped | `Contact`; hitstop on confirm |
| 19 | 0.317 | Hold end | −0.18 | +36 / +15 | 92/−3 | 25/−10 | — | — | — |
| 22 | 0.367 | Overshoot | −0.16 | +40 / +12 | 96/−2 | 35/−15 | — | — | Trail off |
| 26 | 0.433 | Rear foot steps up | −0.12 | +15 / +8 | 65/−15 | 50/−20 | lift → plant −10 / +12 | — | `FootPlant R` at f28 |
| 36 | 0.600 | Guard | −0.10 | −15 / +5 | 45/−25 | 55/−20 | −12 / +12 | — | `Recovered` |

## Checks

- **Skid at f14–16:** the front foot slides 0.5 studs *by design*. Mark it as `skid` in the contact ledger so C4 accepts it, and put dust on that foot. All other planted intervals: drift ≤0.05.
- **HRP versus body:** body offsets stay ≤0.25 studs. The travel belongs to the HRP.
- **Line of action:** f10 shows a straight line from the trailing leg through the torso, which reads as speed ([note 24](24%20Squash%20and%20stretch%20without%20scale.md)).
- **Startup:** contact at f17 = 0.283 s. Compare with the Smash Mario dash attack's 6 f startup. This is a committed move, not a poke; gameplay must approve the timing.

## Failure checklist

- [ ] Feet planted during the fastest travel (skating).
- [ ] HRP tween linear while the body shows acceleration (mismatch).
- [ ] Warping continues after f15 (magnetised hit).
- [ ] A generic afterimage dash look (owner rejected).
- [ ] No braking pose; the punch fires mid-glide (reads as sliding).

## Sources and what was read

- [Unreal root motion](https://dev.epicgames.com/documentation/en-us/unreal-engine/root-motion-in-unreal-engine) and the [God of War summary](https://videohighlight.com/v/hE5tWF-Ou2k) (via notes 15 and 22).
- [Ultimateframedata Mario](https://ultimateframedata.com/mario) (dash attack).
- Vault: [Q dash](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Q%20dash.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (dash look 2026-10-10).

## Evidence limits and next exercise

An unrendered proposal. **Exercise:** script the HRP curve and key the body offline. Log per-frame HRP speed against the body pose phase, and confirm that both feet are airborne whenever HRP speed exceeds walk speed.

Related: [Index](INDEX.md) · [Root motion](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md) · [Motion warping](22%20Motion%20warping%20and%20target%20alignment.md) · [Rigid-leg geometry](14%20Rigid-leg%20reach%20geometry.md) · [Jab chain ledger](L1%20Pose%20ledger%20-%20jab%20chain.md)
