---
title: "Pose ledger: spinning back kick"
tags: [research, animation, r6, pose-ledger, kick, spin]
date: 2026-10-25
status: worked-example-proposal
implementation: false
---

# Pose ledger: spinning back kick

**Purpose:** a right-leg spinning back kick on R6 that passes every clause of the owner's kick standard: anticipation 0.15–0.3 s, a 3–6 f strike, root yaw 30–90°+, torso counter-lean, a planted pivot foot, opposite arms, a 2-frame contact hold and a 0.2–0.4 s recovery.

## Assumptions

- 60 fps. Orthodox start (left foot forward).
- The body spins **clockwise** (negative yaw) about the **left support foot**: root position = foot + R(ψ) × (root − foot) at every key ([spins](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md)).
- Root yaw is stored cumulatively, with keys ≤90° apart. Leg pitch + = forward/up relative to the torso.

| F | t | Phase | Root yaw (cum.) | Root (f, l, h) | Torso pitch | Head yaw (rel.) | R leg (pitch / out) | L leg | Arms (R / L) | Support / event |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.000 | Guard | 0 | 0, 0, −0.10 | +5 | +15 | −12 / 0 | +12 / 0 | 45/−25, 55/−20 | Both planted |
| 6 | 0.100 | Coil (opposite) + weight shift | +20 | 0, −0.45, −0.15 | +3 | +5 | −15 / 0 (light) | +5 / 0 | 50/−10, 60/−30 | Mass over the left foot by f6 |
| 9 | 0.150 | Turn starts | 0 | 0, −0.45, −0.15 | 0 | −60 (head leads right) | −10 / 0 | 0 / 0 | 30/10, 40/10 (tuck) | `Telegraph` |
| 12 | 0.200 | Spin, the right foot lifts | −60 | 0, −0.45, −0.10 | −5 | −60 (spot held) | +30 / 5 | 0 / 0 | 20/10, 20/10 | Anticipation window 0.2 s ✓ |
| 14 | 0.233 | Chamber | −120 | 0, −0.45, −0.08 | −10 | +60 (whip, re-acquires over the right shoulder) | +65 / 10 | 0 / 0 | 20/15, 30/15 | Strike phase starts |
| 16 | 0.267 | Back to the target | −180 | 0, −0.45, −0.08 | −20 | +70 | +70 / 15 | 0 / 0 | −10/30, 60/40 | — |
| 18 | 0.300 | Extension | −250 | 0, −0.45, −0.08 | −30 (counterweight) | +60 | +95 / 20 | 0 / 0 | −20/40, 90/80 (balance) | `Release`, foot Trail on |
| 19 | 0.317 | **Contact (heel)** | −270 | 0, −0.45, −0.08 | −32 | +55 | +100 / 20 | 0 / 0 | −20/40, 90/80 | `Contact`; strike f14–19 = 5 f ✓ |
| 21 | 0.350 | Contact hold end | −272 | same | −32 | +55 | +100 / 20 | 0 / 0 | same | 2-frame hold ✓; hitstop 6–8 f on confirm |
| 24 | 0.400 | Re-chamber | −320 | 0, −0.40, −0.10 | −15 | +20 | +60 / 10 | 0 / 0 | 20/20, 60/20 | Trail off |
| 28 | 0.467 | Descend | −350 | +0.20, −0.25, −0.12 | 0 | +10 | +20 / 0 | −5 / 0 | 40/−15, 55/−20 | — |
| 30 | 0.500 | Plant | −355 | +0.30, −0.10, −0.12 | +3 | +12 | +12 / 0 (new front) | −12 / 0 | 45/−20, 55/−20 | `FootPlant R`; planned spot 0.6 forward |
| 36 | 0.600 | Settled guard (switched stance) | −360 | +0.30, 0, −0.10 | +5 | +15 | +12 / 0 | −12 / 0 | 55/−20, 45/−25 | Recovery f21–36 = 0.25 s ✓ |

## Owner-standard checks (computed from the table)

- Root yaw change in [strike − 0.3 s, strike] = from f1 to f19: about 270°, well over 15° ✓.
- Support foot (left) planted f0–f30. Its position is fixed by orbiting the root about it; only its orientation pivots ✓. Verify C4 ≤0.05 studs total.
- Torso leans back (−30 to −32) against the extended leg ✓. Arms swing opposite: the left arm opens to 90/80 as the right leg extends ✓.
- Largest per-frame yaw: f14→f16 (30°/f) and f16→f18 (35°/f). Keys ≤90° apart ✓.
- Kick height: hip pitch 100 plus torso pitch −32 puts the heel around torso height (a body kick). For a head-height kick, raise the hip pitch toward 120 with torso −40 ([geometry](14%20Rigid-leg%20reach%20geometry.md)).

## Failure checklist

- [ ] Spin about the torso centre while the left foot is "planted" (the foot orbits about 0.5 studs).
- [ ] No coil before the turn (no anticipation).
- [ ] The head locked to the torso (orientation lost mid-spin).
- [ ] The leg extends with the torso upright (the owner's "leg raise").
- [ ] Recovery snaps back to the original stance instead of the planned forward plant.

## Sources and what was read

- [R6 crouches and kicks owner standard](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) (vault).
- Folder notes [12](12%20Faking%20hip-shoulder%20separation.md), [13](13%20Weight%20shift%20over%20the%20support%20foot.md), [17](17%20Head%20and%20gaze%20during%20strikes.md) and [23](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md).
- Vault real-life references: [Kukkiwon kick study](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/13%20Kukkiwon%20-%20read%20preparation%20extension%20retraction%20and%20placement%20separately.md). It was not re-viewed in this pass; it is the recommended footage to inspect before keying.

## Evidence limits and next exercise

An unrendered proposal. **Exercise:** open the Kukkiwon footage listed in the vault study and sample the preparation, extension, retraction and placement. Compare its timing proportions with this table (anticipation : strike : recovery), adjust, then key and run C3, C4 and C6.

Related: [Index](INDEX.md) · [Spins](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md) · [Head and gaze](17%20Head%20and%20gaze%20during%20strikes.md) · [Heavy haymaker ledger](L2%20Pose%20ledger%20-%20heavy%20haymaker.md) · [Numerical checks](34%20Numerical%20motion%20checks%20for%20keyframe%20data.md)
