---
title: "Pose ledger: heavy haymaker (grounded and jump-spin variants)"
tags: [research, animation, r6, pose-ledger, haymaker, spider-man]
date: 2026-10-25
status: worked-example-proposal
implementation: false
---

# Pose ledger: heavy haymaker (grounded and jump-spin variants)

**Purpose:** two R6 haymaker plans:

- **A**, a grounded charged haymaker that demonstrates coil, successive breaking and elasticity (the owner's 2026-10-25 request);
- **B**, a timing skeleton for the jump-spin haymaker the owner demanded for Spider-Man's X punch, built only from what the vault's sampled reference evidence supports.

## Variant A: grounded right haymaker (54 f = 0.9 s, contact f28)

Assumptions:

- left foot forward;
- right-hand strike: load = torso yaw negative (right shoulder back), release = positive;
- the front (left) foot is the pivot during the release, with the root orbiting about it ([spins](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md));
- the rear foot pivots on its ball, then steps through as a planned contact change.

| F | t | Phase | Root (f, l, h) | Torso yaw / pitch | Head yaw | R arm | L arm | Legs / support | Event |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.000 | Guard | 0, 0, −0.10 | −15 / +5 | +15 | 45 / −25 | 55 / −20 | Both planted | — |
| 6 | 0.100 | Load begins | 0, +0.10, −0.20 | −30 / +3 | +30 | 0 / 40 | 70 / −20 | Weight to the rear right | `Telegraph` |
| 14 | 0.233 | **Loaded extreme** | −0.05, +0.20, −0.30 | −55 / −5 | +55 | −40 / 55 | 90 / −30 (aiming) | Rear leg vertical, front light | Charge VFX at the right fist |
| 20 | 0.333 | Hold (1–2° drift only) | −0.05, +0.20, −0.30 | −58 / −5 | +55 | −45 / 57 | 92 / −30 | — | — |
| 21 | 0.350 | Hips lead | −0.03, +0.18, −0.30 | −57 / −4 | +55 | −45 / 57 | 90 / −30 | Hip counter-yaw releases first | — |
| 23 | 0.383 | Unwind | +0.05, +0.10, −0.28 | −35 / 0 | +35 | −10 / 50 | 70 / −20 | Rear heel turns out | `Release`, Trail on |
| 25 | 0.417 | Fastest (23°/f) | +0.20, 0, −0.25 | 0 / +5 | 0 | 40 / 40 | 45 / −10 | — | — |
| 27 | 0.450 | Late release | +0.35, −0.10, −0.22 | +35 / +10 | −30 | 80 / 25 | 25 / 5 (pull) | Front foot = pivot | — |
| 28 | 0.467 | **Contact** | +0.45, −0.15, −0.20 | +60 / +12 | −45 (clamp) | 95 / 20 | 20 / 10 | Front planted, rear on its ball | `Contact`; hitstop 8 f on confirm |
| 30 | 0.500 | Hold end | +0.46, −0.15, −0.20 | +62 / +12 | −45 | 95 / 20 | 20 / 10 | — | — |
| 33 | 0.550 | Overshoot (elastic) | +0.50, −0.15, −0.18 | +75 / +14 | −45 | 100 / 10 | 30 / 30 (fling) | — | Trail off |
| 36 | 0.600 | Rear foot lifts | +0.48, −0.12, −0.15 | +60 / +10 | −40 | 85 / 5 | 45 / 10 | Rear right lifts (clearance 0.05) | — |
| 40 | 0.667 | Step-through plant | +0.40, −0.05, −0.15 | +40 / +8 | −30 | 60 / 0 | 55 / −10 | Right plants 0.4 fwd | `FootPlant R` |
| 48 | 0.800 | Settle | +0.10, 0, −0.12 | +5 / +6 | −5 | 50 / −20 | 55 / −20 | — | — |
| 54 | 0.900 | Guard (switched stance allowed) | 0, 0, −0.10 | −15 or +15 / +5 | ±15 | 45 / −25 | 55 / −20 | Both planted | `Recovered` |

**Notes:**

- Successive breaking: hips at f21, torso peak speed at f24–26, arm peak at f26–28, head stable ([note 11](11%20Successive%20breaking%20across%20five%20joints.md)).
- Elasticity: one squash (f14–20, root −0.30) → stretch line at f28 (rear leg, torso and arm aligned) → a single overshoot at f33 ([note 24](24%20Squash%20and%20stretch%20without%20scale.md)).
- The 115° torso swing over f23–f28 (about 23°/f) stays inside C1's 30°/f torso limit.

## Variant B: jump-spin haymaker, a timing skeleton for Spider-Man's X punch

**Evidence boundary.** The vault study [Haymaker reference - preserve the airborne action](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/01%20Haymaker%20reference%20-%20preserve%20the%20airborne%20action.md) inspected 24 sampled frames (0.1 s spacing) of `C:/Users/hayks/Videos/Desktop/Desktop 2026.10.24 - 23.11.25.01.mp4`, 5.38–7.40 s. It observed:

- the approach at 5.45 s;
- clear airborne separation from 5.65 s;
- an elevated, turning torso with trail at 5.75–5.95 s;
- descent toward ground contact with dust at 6.35–6.45 s;
- a large radial burst at 6.65 s;
- the target travelling away at 6.95–7.25 s.

It did **not** establish an exact 360° turn, the collision frame or the jump height. The owner rule keeps the clip's ~0.6 s carry plus pin before the launch (an exception to the 0.35 s cap for this move only) and replaces fire with air, force and dust.

This pass **did not reopen the video.** Re-inspect it before keying.

| Clip time | Move time (s) | F at 60 fps | Phase | R6 plan (proposal) |
|---|---|---|---|---|
| 5.38–5.65 | 0.00–0.27 | 0–16 | Approach → takeoff | Last 6 f: squash (root −0.4, torso pitch +20, arms −40 behind); takeoff at f16 with the arms swinging up to 120 |
| 5.65–5.95 | 0.27–0.57 | 16–34 | Rising, spin builds | Root yaw keyed every ≤72° (cumulative); arms and legs tucked (hips +40, arms out 10–20) during the fastest turn; head spots the target |
| 5.95–6.35 | 0.57–0.97 | 34–58 | Apex hang → descending strike | 4–6 f hang with the right arm chambered (−40 / 60); then the strike arc down/forward (the arm toward 100 / 20, torso yaw toward +60). **Contact frame: verify in the reference** |
| (carry/pin) | ~0.6 s, per the owner rule | ~36 f | Carry + pin | Paired solve with the target anchored to the fist ([two-actor note](../../Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md)); ground contact at about 6.35–6.45 |
| 6.35–6.45 | 0.97–1.07 | 58–64 | Ground arrival | Landing squash: root −0.4, front foot plants, dust at the real contact |
| 6.65 | 1.27 | 76 | Release burst | Drive through: torso +10° continuation, burst VFX (air, force, dust; non-mesh), hitstop up to 12 f, trauma 0.45 |
| 6.95–7.25 | 1.57–1.87 | 94–112 | Target launched; attacker recovery | 15–20 f settle into guard; no snap to idle |

**Rejection rules (from the vault study):**

- the airborne stage disappears;
- the fist contacts while visibly away from the target;
- the striking hand switches without a motivated turn;
- recovery snaps to idle.

## Failure checklist

- [ ] Variant A's front foot not used as the rotation pivot (slides, C4).
- [ ] A dead hold at f14–20 (needs a 1–2° drift).
- [ ] Variant B keyed without re-inspecting the reference interval.
- [ ] The carry exception copied to other moves.
- [ ] Fire VFX instead of air, force and dust.

## Sources and what was read

- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (2026-10-24 X punch decision, 2026-10-25 haymaker correction and elasticity request), the haymaker reference study above, and [Coil and spin axis](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/04%20R6%20coil%20unwind%20and%20a%20legible%20spin%20axis.md).
- Folder notes [11](11%20Successive%20breaking%20across%20five%20joints.md), [12](12%20Faking%20hip-shoulder%20separation.md), [23](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md) and [24](24%20Squash%20and%20stretch%20without%20scale.md).

## Evidence limits and next exercise

Both variants are unrendered proposals. Variant B's frames are mapped from someone else's sparse samples. **Exercise:** reopen the reference at 5.38–7.40 s with dense sampling (≥0.033 s spacing) around 5.95–6.45. Fix the contact and pin frames, then key a body-only witness and compare with matched views.

Related: [Index](INDEX.md) · [Jab chain ledger](L1%20Pose%20ledger%20-%20jab%20chain.md) · [Aerial slam ledger](L4%20Pose%20ledger%20-%20aerial%20slam.md) · [Successive breaking](11%20Successive%20breaking%20across%20five%20joints.md) · [Spins](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md)
