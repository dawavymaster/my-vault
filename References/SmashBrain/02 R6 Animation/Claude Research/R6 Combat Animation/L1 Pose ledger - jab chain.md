---
title: "Pose ledger: jab chain (4-hit M1 string)"
tags: [research, animation, r6, pose-ledger, m1, combo]
date: 2026-10-25
status: worked-example-proposal
implementation: false
---

# Pose ledger: jab chain (4-hit M1 string)

**Purpose:** a complete frame-by-frame R6 pose plan for SMASH's 4-hit M1 string (jab, cross, hook, uppercut finisher) that Claude can key directly and then verify.

## Contract and assumptions

- 60 fps. Hits 1–3 each occupy one 22-frame M1 cadence (0.37 s). The finisher clip is 36 f, followed by the 1.1 s post-combo pause.
- **Contact frames (f6/f7/f8/f10) are placeholders.** Time-warp them to each hero's real `m1.contacts` (Animations 323 method).
- Orthodox stance: left foot forward, left leg pitch +12, right leg pitch −12 (stride ≈0.83 studs, root drop 0.04; see [geometry](14%20Rigid-leg%20reach%20geometry.md)).
- Body-term convention from [note 01](01%20R6%20joint%20map%20and%20rotation%20axes.md):
  - torso yaw + turns left, − turns right (right shoulder back);
  - arm "pitch/out", where negative out = across the body;
  - root = (fwd, lat, height), with lat + to the right.
- Torso yaw changes over 12° assume the [hip-compensation recipe](12%20Faking%20hip-shoulder%20separation.md) or a rear-foot ball pivot (owner standard: pivot allowed, position fixed).
- On confirm, client hitstop is 3/3/4/8 f ([hitstop](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md)). Never extend server hitstun.

## Hit 1: lead (left) jab, contact f6

| F | t | Phase | Root (f, l, h) | Torso yaw / pitch | Head yaw | R arm | L arm | Support / event |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.000 | Guard | 0, 0, −0.10 | −15 / +5 | +15 | 45 / −25 | 55 / −20 | Both planted |
| 2 | 0.033 | Counter (dip) | 0, 0, −0.15 | −12 / +5 | +12 | 45 / −25 | 45 / −15 | — |
| 4 | 0.067 | Release | +0.05, 0, −0.13 | −20 / +6 | +20 | 48 / −25 | 70 / −10 | `Release`, Trail on |
| 6 | 0.100 | **Contact** | +0.15, −0.05, −0.12 | −28 / +8 | +28 | 50 / −25 | 90 / −3 | `Contact` |
| 8 | 0.133 | Hold end | +0.16, −0.05, −0.12 | −29 / +8 | +29 | 50 / −25 | 90 / −3 | 2-frame hold |
| 10 | 0.167 | Overshoot | +0.15, −0.04, −0.12 | −27 / +7 | +27 | 50 / −25 | 94 / −2 | Trail off |
| 14 | 0.233 | Retract | +0.08, 0, −0.12 | −20 / +5 | +20 | 45 / −22 | 65 / −15 | — |
| 18 | 0.300 | Re-guard / load the cross | +0.04, +0.05, −0.13 | −24 / +4 | +24 | 40 / −20 | 55 / −20 | Weight drifts to the rear right |
| 21 | 0.350 | Cross anticipation | +0.02, +0.10, −0.15 | −28 / +3 | +28 | 35 / −15 | 55 / −20 | = hit 2 f0 |

## Hit 2: rear (right) cross, contact f7

| F | t | Phase | Root | Torso yaw / pitch | Head | R arm | L arm | Support / event |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.000 | Loaded | +0.02, +0.10, −0.15 | −28 / +3 | +28 | 35 / −15 | 55 / −20 | Rear right loaded |
| 3 | 0.050 | Unwind begins (hips lead at f2) | +0.08, +0.05, −0.14 | −20 / +5 | +20 | 50 / −10 | 50 / −15 | `Release` |
| 5 | 0.083 | Fastest | +0.18, 0, −0.13 | +5 / +8 | −5 | 75 / −5 | 40 / −10 | Rear heel turns out (ball fixed) |
| 7 | 0.117 | **Contact** | +0.30, −0.10, −0.12 | +22 / +10 | −22 | 92 / −3 | 30 / −10 (scissor pull) | `Contact` |
| 9 | 0.150 | Hold end | +0.31, −0.10, −0.12 | +23 / +10 | −23 | 92 / −3 | 30 / −10 | — |
| 11 | 0.183 | Overshoot | +0.30, −0.10, −0.12 | +25 / +9 | −25 | 96 / −2 | 40 / −15 | — |
| 15 | 0.250 | Retract | +0.18, −0.08, −0.12 | +5 / +6 | −5 | 60 / −20 | 55 / −20 | Guard restored on the left first |
| 21 | 0.350 | Hook anticipation | +0.15, −0.15, −0.15 | +25 / +5 | −25 | 45 / −25 | 85 / +55 (hook chamber) | Weight to the front left |

## Hit 3: lead (left) hook, contact f8

| F | t | Phase | Root | Torso yaw / pitch | Head | R arm | L arm | Support / event |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.000 | Loaded | +0.15, −0.15, −0.15 | +25 / +5 | −25 | 45 / −25 | 85 / 55 | — |
| 4 | 0.067 | Unwind | +0.15, −0.12, −0.17 | +10 / +6 | −10 | 45 / −25 | 88 / 65 | `Release` |
| 6 | 0.100 | Fastest | +0.16, −0.08, −0.18 | −15 / +7 | +15 | 45 / −25 | 90 / 75 | Front foot pivots on the ball |
| 8 | 0.133 | **Contact** | +0.17, −0.05, −0.18 | −35 / +8 | +35 | 50 / −25 | 90 / 80 | `Contact` |
| 10 | 0.167 | Hold end | same | −36 / +8 | +36 | — | 90 / 80 | — |
| 12 | 0.200 | Overshoot | +0.17, −0.04, −0.18 | −40 / +7 | +40 | 50 / −25 | 88 / 85 | — |
| 16 | 0.267 | Return | +0.12, 0, −0.18 | −20 / +5 | +20 | 45 / −25 | 55 / −20 | — |
| 21 | 0.350 | Finisher load (crouch) | +0.10, +0.10, −0.30 | −30 / +12 | +30 | −10 / +5 (low, behind) | 60 / −20 | Legs splay fore/aft (±30) |

## Hit 4: rear uppercut finisher, contact f10 (36 f clip)

| F | t | Phase | Root | Torso yaw / pitch | Head (yaw / pitch) | R arm | L arm | Support / event |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.000 | Crouched load | +0.10, +0.10, −0.30 | −30 / +12 | +30 / +5 | −10 / 5 | 60 / −20 | Squash |
| 4 | 0.067 | Drive starts (root first) | +0.12, +0.05, −0.28 | −20 / +10 | +20 / 0 | 10 / 5 | 60 / −20 | `Release` |
| 7 | 0.117 | Rising | +0.18, 0, −0.10 | 0 / +2 | 0 / −5 | 70 / 5 | 55 / −20 | — |
| 10 | 0.167 | **Contact** | +0.22, −0.05, +0.10 | +15 / −8 | −15 / −10 | 150 / 5 | 60 / −20 | `Contact`; stretch line |
| 12 | 0.200 | Hold end | +0.22, −0.05, +0.10 | +16 / −8 | — | 150 / 5 | — | Hitstop 8 f on confirm |
| 15 | 0.250 | Overshoot | +0.22, −0.05, +0.12 | +18 / −9 | — | 160 / 5 | 55 / −15 | Trail off |
| 22 | 0.367 | Descend | +0.15, 0, 0 | +5 / +2 | −5 / 0 | 100 / 0 | 55 / −20 | — |
| 30 | 0.500 | Guard | +0.05, 0, −0.10 | −15 / +5 | +15 / 0 | 45 / −25 | 55 / −20 | — |
| 36 | 0.600 | Settled | 0, 0, −0.10 | −15 / +5 | +15 / 0 | 45 / −25 | 55 / −20 | Enter the post-combo stance (1.1 s) |

## Self-review against this folder's checks

- Peak angular speed precedes contact (C9): yes by design (f4–5 / f3–6 / f5–7 / f6–9).
- Largest single-frame step: hit 2, torso −20 → +5 over f3→f5 (12.5°/f) and R arm 75 → 92 over f5→f7. All under the C1 limits.
- Off-arm always has a job: guard, scissor pull or chamber ([note 18](18%20Off-arm%20guard%20and%20chamber%20purpose.md)).
- Alternation L-R-L-R and escalation in torso yaw (13° → 50° → 60° → 45° plus a root rise) ([combo strings](25%20Combo%20strings%20and%20repetition%20control.md)).

## Failure checklist

- [ ] Placeholder contact frames not replaced with the real `m1.contacts`.
- [ ] Torso yaw changes without foot compensation or a declared pivot (C4 fails).
- [ ] The finisher's recovery snaps to idle instead of the post-combo stance.
- [ ] Hitstop lengthens server hitstun.

## Sources and what was read

This is a synthesis of this folder's notes:

- frame data ([02](02%20Frame%20budgets%20and%20fighting-game%20frame%20data.md));
- phases ([03](03%20Startup%20active%20recovery%20as%20a%20body%20contract.md));
- arcs ([16](16%20Whole-arm%20lever%20arcs%20for%20punches.md));
- hitstop ([05](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md)).

Project values come from [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Tutorial](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Tutorial.md) (0.37 s cadence) and [Animations 323](../../SMASH%20Production/Animations%20323.md).

## Evidence limits and next exercise

The angles are an original, unrendered proposal. No reference footage was matched. **Exercise:** key this ledger on an offline R6 dummy at 60 fps. Run checks C1, C2, C4 and C8–C10 ([note 34](34%20Numerical%20motion%20checks%20for%20keyframe%20data.md)), then watch at normal speed from the attacker and opponent cameras before any comparison with the live M1.

Related: [Index](INDEX.md) · [Heavy haymaker ledger](L2%20Pose%20ledger%20-%20heavy%20haymaker.md) · [Hit reaction ledger](L8%20Pose%20ledger%20-%20hit%20reaction%20and%20knockdown.md) · [Combo strings](25%20Combo%20strings%20and%20repetition%20control.md) · [Prompt pack](P1%20Claude%20R6%20combat%20animation%20prompt%20pack.md)
