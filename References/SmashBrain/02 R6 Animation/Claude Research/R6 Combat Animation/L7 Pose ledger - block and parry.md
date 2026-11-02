---
title: "Pose ledger: block and parry (both actors)"
tags: [research, animation, r6, pose-ledger, block, parry]
date: 2026-10-25
status: worked-example-proposal
implementation: false
---

# Pose ledger: block and parry (both actors)

**Purpose:** frame plans for a blocked M1 and a parried M1 that make the winner obvious, using SMASH's current timings (parry stun 0.35 s = 21 f).

## Assumptions

- 60 fps.
- Frame 0 = the attacker's contact frame.
- Client hitstop as proposed in [note 05](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md):
  - block: 3 f, attacker only;
  - parry: 7 f, both.
- Guard hold arms come from the Tactical pack in the live game (Animations 323). The angles below describe the target read.

## A. Blocked M1

**Defender** (already in guard hold: arms 105/−22, torso pitch +8, root h −0.12):

| F | t | Phase | Root (f, l, h) | Torso yaw / pitch | Arms (R / L) | Legs | Event |
|---|---|---|---|---|---|---|---|
| 0 | 0.000 | Impact | 0, 0, −0.12 | 0 / +8 | 105/−22, 105/−22 | ±14 planted | Guard spark at the forearm (block colour) |
| 2 | 0.033 | Absorb | −0.06, 0, −0.15 | +5 (away) / +6 | 108/−20, 106/−22 (pushed 3–5° toward the face) | Skid begins | — |
| 6 | 0.100 | Slide end | −0.15, 0, −0.15 | +3 / +7 | 106/−22 | Planned skid 0.15 with a small dust puff | `FootPlant` skid end |
| 12 | 0.200 | Re-settle | −0.15, 0, −0.12 | 0 / +8 | 105/−22 | planted | — |

**Attacker:** a 3 f freeze on its contact pose, then its normal recovery. No reaction pose: the "wall" feel is the defender staying solid.

## B. Parried M1 (defender wins)

**Defender:**

| F | t | Phase | Torso yaw / pitch | Near (R) arm | L arm | Root | Event |
|---|---|---|---|---|---|---|---|
| −2 | −0.033 | Parry ready (inside the window) | 0 / +8 | 100/−15 | 105/−22 | −0.12 h | — |
| 0 | 0.000 | **Deflect extreme** | +10 / +6 | 95/+45 (swept out) | 100/−20 | — | Parry flash at the deflection point; 7 f freeze on both |
| 7 | 0.117 | Release from the freeze | +8 / +6 | 95/+40 | — | — | — |
| 10 | 0.167 | Return to guard | +2 / +8 | 105/−20 | 105/−22 | — | — |
| 14 | 0.233 | **Ready** (counter possible) | 0 / +8 | guard | guard | — | 7 f before the attacker's stun ends |

**Attacker** (parried):

| F | t | Phase | Torso yaw / pitch | Striking arm | Off-arm | Head pitch | Root (f, h) | Event |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.000 | Frozen on contact | as contact | 92/−3 | guard | 0 | 0, −0.12 | Freeze 7 f |
| 7 | 0.117 | Recoil starts | −10 / −5 | 92/−3 | 50/−10 | −10 | — | — |
| 10 | 0.167 | Recoil extreme | −20 / −15 | 70/30 (thrown back and out) | 40/30 (flung) | −20 | −0.2, −0.05 | — |
| 14 | 0.233 | Stagger | −15 / −10 | 40/20 | 35/20 | −10 | −0.25, −0.10 | Enter the stunned loop (vault: `Stunned` loop, prop keys dropped) |
| 21 | 0.350 | Stun ends | guard-compatible pose | 45/−20 | 55/−20 | 0 | −0.25, −0.10 | Control returns; no fall (G-only rule) |

## Read checks

- **Silhouette difference at F10:** the parried attacker is open (arms out 20–30, torso pitched back) while the defender is closed (guard). In a block at F10 the attacker is in normal recovery and the defender is closed. A mute viewer should name them correctly ([note 21](21%20Block%20guard%20impact%20and%20parry%20outcomes.md)).
- **Advantage visible:** the defender is ready at F14, the attacker at F21.
- **Sparks:** block and parry differ in colour, shape and sound.

## Failure checklist

- [ ] The parried attacker plays a light hit reaction (too weak) or a knockdown (too strong, rule).
- [ ] The defender freezes for 3 f on a block (no wall feel).
- [ ] The parry deflect arm reverses for one frame at F0 (twitch; use explicit keys).
- [ ] The attacker's stun ends in a pose that pops into the guard.

## Sources and what was read

- [SSBWiki Hitlag](https://www.ssbwiki.com/Hitlag) (shield and perfect-shield asymmetry).
- [Dreamcancel](https://dreamcancel.com/?p=2109) (blockstun versus hitstun).
- Vault: [Animations 323](../../SMASH%20Production/Animations%20323.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (parry stun 0.35 s, 2026-10-17).

## Evidence limits and next exercise

An unrendered proposal. **Exercise:** stage A and B with two offline dummies, record both from the opponent camera with sound muted, and run a quick name-the-outcome check.

Related: [Index](INDEX.md) · [Block and parry outcomes](21%20Block%20guard%20impact%20and%20parry%20outcomes.md) · [Hitstop](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md) · [Off-arm purpose](18%20Off-arm%20guard%20and%20chamber%20purpose.md) · [Hit reaction ledger](L8%20Pose%20ledger%20-%20hit%20reaction%20and%20knockdown.md)
