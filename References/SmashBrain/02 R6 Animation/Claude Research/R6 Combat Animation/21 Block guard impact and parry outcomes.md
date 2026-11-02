---
title: Block, guard impact and parry outcomes
tags: [research, animation, r6, block, parry, combat]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Block, guard impact and parry outcomes

**Purpose:** make the three defensive outcomes look unmistakably different on R6: blocked, guard broken and parried. A player should know who won the exchange without reading UI.

## Mechanism

- **Frame-data guides:** blockstun is usually shorter than hitstun, so a blocked move gives the attacker less (or negative) advantage. The difference is part of the move's design (Critpoints, Dreamcancel).
- **Smash (SSBWiki Hitlag):** shielding multiplies hitlag by 0.67. On a *perfect shield* the attacker freezes and the defender does not, which is a visible signal of who won. Hitstop asymmetry is a readability tool.
- **Exchange design:** the vault's startup/recovery concept asks to capture hit, block, whiff and interrupt from both players' views and check that each player can say why they won or lost.
- **SMASH current rules (2026-10-17):**
  - parry stun is 0.35 s (21 f at 60 fps);
  - M1 hitstun is 0.3 s;
  - block impact uses the first half of the Tactical `Block Hit/Break` clip;
  - guard break plays the full clip;
  - the guard hold layers pack arms and neck over the hero's footwork (Animations 323).

## R6 translation: the three outcomes

| Outcome | Defender pose | Attacker pose | Hitstop | Sparks (non-mesh) |
|---|---|---|---|---|
| **Block** | Guard: both arms pitch 100–115, out −15 to −25 (fists cross in front of the face/chest), torso pitch +8, root −0.1. On impact: slide back 0.1–0.2 (feet planted with a short skid, or a 1-stud planned skid with dust), torso yaw 5° away, arms push 5° toward the face | Continues its normal recovery; no special pose | 2–3 f on the attacker only, 0 on the defender (a "solid wall" feel) | Small blue/white guard flash at the forearm contact, different shape from a hit spark |
| **Guard break** | Arms flung apart (out 60–80, pitch 40) over 3 f, torso pitch −15 (back), head back 15, stagger step | Follow-through continues; the attacker's next hit is open | 6 f both | A shatter burst of particle shards (not a mesh) |
| **Parry (defender wins)** | A **short decisive deflect**: the near arm sweeps out 45° across 2–3 f and returns; torso yaw 10° toward the deflection; stays planted and ready | **Recoils**: the striking arm is thrown back (pitch −20 from its extended angle) over 3 f, torso pitch −15 back, head back 20, root −0.2, then the stunned loop until 0.35 s ends | 6–8 f on both, with the defender's freeze on the *deflect extreme* | A distinct parry flash (bright ring or star burst) at the deflection point, with a different sound |

**Ownership of feeling:**

- **Block** says "you were stopped", with the attacker unaffected.
- **Parry** says "you were punished": the attacker must look *worse off* than after any other outcome. Its recoil is bigger than a light hit reaction, but it is **not** a knockdown (G-only).
- The defender in a parry should be visibly *ready* 4–6 frames before the attacker recovers. That is the advantage, communicated by pose.

**Block hold vs locomotion:** blocking while moving keeps the legs on locomotion and the guard on the arms, neck and torso. Leave the leg joints unkeyed in the guard clip ([layering](30%20Layering%20priorities%20weights%20and%20fades.md)).

## Failure checklist

- [ ] Block, guard break and parry share the same spark or freeze.
- [ ] The parried attacker looks barely affected (the parry has no read).
- [ ] The parry reaction includes a fall (G-only rule).
- [ ] The guard pose hides the head from the camera, or opens the body (looks unguarded).
- [ ] The block slide moves the feet without a skid plan (sliding feet).
- [ ] The defender's freeze lasts as long as the attacker's on a block (no wall feel).

## Sources and what was read

- [SSBWiki Hitlag](https://www.ssbwiki.com/Hitlag): read the shield and perfect-shield rules.
- [Critpoints](https://critpoints.net/2023/02/20/frame-data-patterns-that-game-designers-should-know/) and [Dreamcancel](https://dreamcancel.com/?p=2109): read the hitstun/blockstun definitions.
- Vault: [Animations 323](../../SMASH%20Production/Animations%20323.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (parry stun 0.35 s), [Startup threat and recovery as promises](../../../14%20Studio%20Production/Knowledge/Concepts/Startup%20threat%20and%20recovery%20as%20promises.md).

## Evidence limits and next exercise

All pose angles are proposals. **Exercise:** stage the hit, block, break and parry outcomes of one M1 between two dummies. Record each from both players' cameras and ask a viewer to name the outcome with sound muted. Revise any pair that is confused.

Related: [Index](INDEX.md) · [Block and parry ledger](L7%20Pose%20ledger%20-%20block%20and%20parry.md) · [Hitstop](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md) · [Contact holds](07%20Contact%20holds%20and%20impact%20frames.md) · [Off-arm purpose](18%20Off-arm%20guard%20and%20chamber%20purpose.md)
