---
title: Combo strings and repetition control
tags: [research, animation, r6, combos, m1, repetition]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Combo strings and repetition control

**Purpose:** structure SMASH's 4-hit M1 string so it flows hit to hit, escalates to the finisher and does not look repetitive across a whole match.

## Mechanism

- **Chains vs links (Critpoints):** a chain combo needs hitstun longer than the next move's startup. A cancel converts hitstun into frame advantage. The animation equivalent: the next hit's startup must fit inside the time the previous hit gives.
- **Repetition:** Cooper's fundamentals list "Distinction vs Homogeneity" and "Repetition" under **Context**. Players see M1s hundreds of times per session, so they need variety without losing identity. Tokuda's comment in the God of War roundup makes the same point: controls stay the same while reactions vary, so players do not get bored.
- **Rhythm:** a string is a rhythm, not a list. Hi-Fi Rush placed key poses on the beat (CEDEC 2023 coverage). Strings feel musical when the contacts fall on a regular pulse and the finisher lands on an accented beat.
- **SMASH rules:**
  - M1 cadence 0.37 s (22 f);
  - M1 hitstun 0.3 s (18 f);
  - the finisher is the 4th hit;
  - no endless lock when attackers alternate;
  - post-combo pause 1.1 s (2026-10-25);
  - punches slow more, with a very short tail (2026-10-12).

## R6 translation: a 4-hit string blueprint

| Hit | Limb / type | Contact frame within its 22 f | Body escalation | Distinct silhouette cue |
|---|---|---|---|---|
| 1 | Lead hand jab | f6 | Torso yaw 15° | Narrow, fast, minimal root |
| 2 | Rear hand cross | f7 | Torso yaw 35°, root fwd 0.25 | Torso fully turned, arms scissor |
| 3 | Hook, body blow or kick (hero style) | f8 | Torso yaw 45°, root drop 0.15 | A different plane: horizontal hook or low line |
| 4 | Finisher (uppercut, haymaker or kick) | f9–10 within its own longer clip; recovery into the 1.1 s pause | Root rise or lunge, the biggest arc | The largest silhouette change; strongest hitstop and VFX |

**Flow rules:**

- Hit *n*'s recovery frames 12–21 must be hit *n+1*'s anticipation: weight already shifting, the opposite shoulder already back ([startup contract](03%20Startup%20active%20recovery%20as%20a%20body%20contract.md)).
- **Alternate sides** (left/right) for hits 1–3. Two same-side hits in a row need a visible re-chamber, which costs frames.
- Contacts at f6, f7 and f8 in successive 22-frame clips give a slightly *accelerating* feel. If the server contact times are fixed, time-warp the clips to them, as Animations 323 does, and do not change server timing.
- **Escalate** the per-hit hitstop (3 → 3 → 4 → 8 f) and trauma (0.08 → 0.08 → 0.1 → 0.25).

**Variation without noise:**

- 2 mirrored variants per hit slot, chosen by which side the previous hit used.
- Small torso offsets (±3–5°) and root offsets (±0.05) per instance.
- Per-hero style: same timing, different arcs. A boxer's tight hooks versus a brawler's wide swings ([weight classes](33%20Character%20weight%20classes%20as%20timing%20multipliers.md)).

## Failure checklist

- [ ] Every hit restarts from neutral guard.
- [ ] Two consecutive hits with the same limb, same plane and same angle.
- [ ] The finisher no bigger than hit 3.
- [ ] Contacts drift relative to server contact times after an edit.
- [ ] The string's last recovery snaps to idle instead of settling into the 1.1 s pause pose.
- [ ] Random variation applied to the head or contact pose (inconsistent read).

## Sources and what was read

- [Critpoints](https://critpoints.net/2023/02/20/frame-data-patterns-that-game-designers-should-know/): read the chain, link and cancel conditions.
- [gameanim.com five fundamentals](https://www.gameanim.com/?p=52801): read the Context sub-concepts.
- [PlayStation Blog roundup](https://blog.playstation.com/?p=370399): read Tokuda on variation.
- [gameanim.com Hi-Fi Rush CEDEC coverage](https://www.gameanim.com/?p=106877): read key poses on the beat.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Animations 323](../../SMASH%20Production/Animations%20323.md), [Tutorial](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Tutorial.md) (0.37 s cadence), [R6 combo contact and recovery staging](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/R6%20combo%20contact%20and%20recovery%20staging.md).

## Evidence limits and next exercise

The f6/f7/f8 contact progression is a proposal and must be reconciled with each hero's real `m1.contacts`. **Exercise:** record a full 4-hit string from the gameplay camera at normal speed. Mark the contact frames, and check that the finisher's silhouette differs from hits 1–3 by at least two of the following: torso yaw, root height, limb plane.

Related: [Index](INDEX.md) · [Jab chain ledger](L1%20Pose%20ledger%20-%20jab%20chain.md) · [Beat-locked timing](26%20Beat-locked%20timing%20for%20cinematic%20barrages.md) · [Hitstop](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md) · [Weight classes](33%20Character%20weight%20classes%20as%20timing%20multipliers.md)
