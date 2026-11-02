---
title: Hitstop and hit vibration on rigid R6
tags: [research, animation, r6, hitstop, game-feel, combat]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Hitstop and hit vibration on rigid R6

**Purpose:** explain how professional fighters time and shape the impact freeze, and how to apply it to R6 characters in Roblox as client-side presentation without changing server combat.

## Mechanism (from sources)

**Hitstop** (also called hitlag or impact freeze) pauses both fighters for a few frames when a hit lands.

- **Sakurai's account (Famitsu column, translated by Source Gaming):**
  - Both fighters freeze for the same time. Damage sets the base length, and moves can carry their own multiplier: Marth's sword tip gets more than the blade.
  - Electric hits get more, projectiles less, and there is a cap so huge hits do not stall play. In free-for-all games a long freeze lets a third player interfere.
  - The victim vibrates, and in Smash the attacker vibrates slightly too. Hurtboxes do not move with the vibration.
  - **Grounded fighters shake side to side; airborne fighters shake up and down**, because vertical shake on the ground would push feet into the floor.
  - Shake amplitude scales with camera distance and starts large, then decays across the freeze.
  - The victim's first frame is the flinch pose. The game blends into the hurt animation over **four frames** during the freeze.
  - The attacker keeps creeping forward at a barely visible speed during the stop.
- **Smash formulas (SSBWiki):** Ultimate hitlag ≈ ⌊(damage × 0.65 + 6) × modifiers⌋, so a 15% move gives 15 frames. The cap is 30 frames (20 in Melee). Electric multiplies by 1.5 and shielding by 0.67.
- **Street Fighter-style values (Sonic Hurricane):** about 9 frames for lights, 11 for mediums and 13 for hards. Old SF2 used about 14 regardless of strength. Projectiles freeze only the victim, for about 12 frames. Guilty Gear Strive's Dustloop page lists Burst hitstop at 15–16 frames.
- **3D fighters** (Tekken, Virtua Fighter) use little visible hitstop, per Sakurai. God of War snaps the target to its hit pose and holds both characters "for a moment", according to Christian Wohlwend's comment.

## R6 translation for SMASH (proposal, needs owner approval and playtest)

SMASH is networked and server-authoritative. Hitstop must be **client presentation only**: it never pauses server timers, hitstun, the M1 cadence, or the G-only control rules. Proposed values at 60 fps, shorter than 2D fighters' because Roblox players also feel network delay and the owner asked for snappy, never sluggish, fighting:

| Hit class | Freeze frames | Seconds | Shake amplitude (studs, start → end) |
|---|---|---|---|
| M1 1–3 (12 dmg) | 3–4 | 0.05–0.067 | 0.06 → 0 |
| Boosted M1 / medium (14–25) | 5–6 | 0.083–0.1 | 0.08 → 0 |
| Finisher / heavy (26+) | 7–9 | 0.117–0.15 | 0.12 → 0 |
| G ability / cinematic | up to 12 | 0.2 | 0.15 → 0 |
| Cap | 12 | 0.2 | — |

**How to apply it on R6:**

1. On the client's hit-confirm event (the FX `Hit` remote), call `AdjustSpeed(0)` on both characters' active tracks (AnimationTrack supports speed 0 to freeze). After N frames call `AdjustSpeed(prior)`. Do not stop the tracks, or fades will blend.
2. The victim's frozen pose should be the **first flinch frame**, not its pre-hit pose. Set the reaction track to start at its first frame with speed 0, then let the 4-frame blend happen as the freeze releases.
3. **Shake** the visual body, never the HRP. Offset the RootJoint `Transform` in the victim's local lateral axis when grounded and vertical axis when airborne. Use an alternating sign each frame with linear decay. Apply the attacker's shake at 30% amplitude.
4. **Attacker creep:** let the attacker's track run at 0.05–0.1 speed instead of 0, to keep a sense of push.
5. Pause trails and particles on the striking limb too. A trail that keeps flowing while the body is frozen breaks the effect. Set the Trail lifetime or emission for the duration, as the project's VFX lifecycle notes describe.

**Do not** freeze locomotion on the server, delay damage, or add extra hitstun. That would alter combat (owner rules: hitstun 0.3 s, G-only stun/knockdown).

## Failure checklist

- [ ] Freeze also pauses server timers or input buffers. Freezes are presentation only.
- [ ] Vertical shake on a grounded victim (feet clip into the floor).
- [ ] Victim frozen in the pre-hit pose (the hit reads as late).
- [ ] Trails keep streaming during the freeze.
- [ ] Every hit uses the same freeze. Scale it by hit class.
- [ ] Freezes stacking in multi-hit barrages until the move feels slow. Cap the total per second, or use 2–3 frames for barrage ticks.
- [ ] Shake applied to the HRP (moves hitboxes and replicates).

## Sources and what was read

- [Source Gaming translation of Sakurai's column 490](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/): read in full via fetch summary, including the vibration, the four-frame blend and the attacker creep.
- [SSBWiki Hitlag](https://www.ssbwiki.com/Hitlag): read the formulas, caps and modifiers.
- [Sonic Hurricane, Impact Freeze](https://sonichurricane.com/?p=1043): read the per-strength values and projectile handling.
- [Dustloop GGST Mechanics](https://dustloop.com/w/GGST/Mechanics): partial read (first 100k characters). Burst hitstop only; the full attack-level table was not reached.
- [PlayStation Blog roundup](https://blog.playstation.com/?p=370399): read Wohlwend on snap-to-hit-pose and hold.
- [Roblox AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack): read the AdjustSpeed(0) freeze example and the default fade of 0.1.

## Evidence limits and next exercise

The SMASH values are proposals. Sakurai's video on hitstop techniques was not watched. **Exercise:** in an offline place, script two dummies trading M1s with freezes of 0, 3, 6 and 9 frames. Record normal-speed clips and judge "impact versus sluggishness". Then confirm that server hit times stay identical, using marker logs.

Related: [Index](INDEX.md) · [Camera shake](06%20Camera%20shake%20with%20a%20trauma%20model.md) · [Contact holds](07%20Contact%20holds%20and%20impact%20frames.md) · [Hit reactions](19%20Hit%20reaction%20tiers%20and%20the%20first-frame%20flinch.md) · [Diagnose twitching before adding hit stops](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Diagnose%20twitching%20before%20adding%20hit%20stops.md)
