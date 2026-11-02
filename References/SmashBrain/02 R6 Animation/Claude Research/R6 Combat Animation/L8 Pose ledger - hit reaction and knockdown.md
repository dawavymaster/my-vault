---
title: "Pose ledger: hit reaction and knockdown"
tags: [research, animation, r6, pose-ledger, hit-reaction, knockdown]
date: 2026-10-25
status: worked-example-proposal
implementation: false
---

# Pose ledger: hit reaction and knockdown

**Purpose:** frame plans for three victim outcomes that fit SMASH's timing rules exactly:

- a light M1 reaction inside 0.3 s hitstun;
- a heavy finisher stagger (no fall);
- a G-ability knockdown with the approved 0.25 s get-up.

## Assumptions

- 60 fps.
- F0 = the server-confirmed hit. During client hitstop the victim holds the **first flinch frame** and then blends into the reaction over 4 f (Sakurai).
- Directions are given for a blow from the front-right. Mirror for the left; pitch back for a frontal blow ([note 19](19%20Hit%20reaction%20tiers%20and%20the%20first-frame%20flinch.md)).

## A. Light M1 reaction (18 f = 0.3 s hitstun)

| F | t | Phase | Torso yaw / pitch / roll | Head yaw / pitch | Arms (R / L) | Root (f, h) | Event |
|---|---|---|---|---|---|---|---|
| 0 | 0.000 | First flinch (held for the 3–4 f hitstop) | +10 / −8 / −4 | +22 / −8 | 60/20, 50/−10 | 0, −0.10 | Fade-in 0 |
| 4 | 0.067 | Blend into the reaction | +12 / −12 / −5 | +25 / −10 | 55/25, 45/−5 | −0.08, −0.12 | — |
| 7 | 0.117 | Peak | +14 / −14 / −5 | +22 / −8 | 50/25, 40/0 | −0.12, −0.13 | — |
| 12 | 0.200 | Recover | +6 / −5 / −2 | +8 / −3 | 45/0, 50/−15 | −0.10, −0.12 | — |
| 18 | 0.300 | **Guard-ready** (control returns) | 0 / +5 / 0 | +15 / 0 | 45/−25, 55/−20 | −0.10, −0.10 | Upper body only if moving |

## B. Heavy finisher stagger (30 f; NOT a knockdown unless the move is G)

| F | t | Phase | Torso yaw / pitch | Head | Arms | Root (f, h) | Legs | Event |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.000 | First flinch (held 8 f) | +20 / −25 | +35 / −20 | 70/60, 60/40 (flung) | 0, −0.10 | One foot unweights | — |
| 8 | 0.133 | Release | +25 / −32 | +38 / −20 | 75/65, 65/45 | −0.20, −0.15 | Rear foot steps back (lift f8) | — |
| 13 | 0.217 | Stagger plant | +20 / −28 | +30 / −15 | 60/50, 55/35 | −0.45, −0.20 | Plant 0.4 back at f13 | `FootPlant` |
| 20 | 0.333 | Re-balance | +8 / −10 | +12 / −5 | 50/10, 50/0 | −0.45, −0.15 | Both planted | — |
| 30 | 0.500 | Guard | 0 / +5 | +15 / 0 | 45/−25, 55/−20 | −0.45, −0.10 | — | Must end by the finisher's hitstun end (gameplay-owned) |

## C. G-ability knockdown (launch → land → downed → 15 f get-up)

Physics owns the trajectory. The animation layers state poses ([note 20](20%20Knockback%20knockdown%20and%20get-up.md)).

| F (from hit) | Phase | Pose |
|---|---|---|
| 0–6 | Launch | Torso pitch −35, head back 30, arms forward/up 80/40, legs trail +25. Held while rising |
| 7–(land − 4) | Air | Slow torso rotation ≤6°/f about the lateral axis with keys ≤90° apart; limbs stable, no noise |
| land − 4 → land | Brace | Arms reach toward the ground: pitch 140, out 30 |
| land → +8 | Impact + bounce | Torso horizontal (pitch about ±85), root lying height ≈0.5; one bounce of 0.2 at +4; dust at the actual contacts |
| hold → `KnockdownUntil` | Downed | Still; a 1° breath on the torso only |
| get-up f0–4 | Push | Arms 120 → 160 under the body; torso pitch 85 → 45 |
| f5–10 | Legs under, rise | Hips swing the legs under (pitch +60 → +10); root lying → standing height |
| f11–14 | Settle | Guard pose, equal to guard frame 0 at f14 (0.25 s ✓) |

## Failure checklist

- [ ] The A reaction outlasts 18 f, or looks ready before control returns.
- [ ] B includes a fall on a non-G move.
- [ ] C's get-up exceeds 15 f or does not end exactly in guard.
- [ ] The frozen hitstop pose is the pre-hit pose.
- [ ] Ragdoll and keyed poses write the same joints (C uses keyed poses; physical KO ragdolls, per the owner's choice).

## Sources and what was read

- [Sakurai via Source Gaming](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/) (first flinch, 4-frame blend).
- [God of War summary](https://videohighlight.com/v/hE5tWF-Ou2k) (hand-animated falls, reduced translation).
- Vault: [Animations 323](../../SMASH%20Production/Animations%20323.md) (`Downed`, `Getting Up`, the 0.25 s get-up and the tiers), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits and next exercise

Unrendered proposals. The live game already uses the purchased hit-pack clips. **Exercise:** decode `HitPack323` Reaction 3 and compare its peak frame and angles with table A. Report only differences that would change readability (e.g. a peak later than f8 or a head snap under 15°).

Related: [Index](INDEX.md) · [Hit reaction tiers](19%20Hit%20reaction%20tiers%20and%20the%20first-frame%20flinch.md) · [Knockback and knockdown](20%20Knockback%20knockdown%20and%20get-up.md) · [Block and parry ledger](L7%20Pose%20ledger%20-%20block%20and%20parry.md) · [Grab and throw ledger](L5%20Pose%20ledger%20-%20grab%20and%20throw.md)
