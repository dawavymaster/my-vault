---
title: M1 string escalation without fatigue
tags: [research, audio, m1, combo, repetition]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# M1 string escalation without fatigue

**Purpose:** make a 4-hit M1 string sound like a rising sentence that ends in a full stop, so the finisher feels earned and the first three hits don't tire the ear.

## Mechanism
A combo is heard as a phrase. Music and speech both build tension by small steps and release it at the end; combat audio can borrow that. Three tools:
1. **Escalation:** each hit in the string is a little brighter, a little longer or a semitone higher than the last, so hit 3 is clearly "closer to the end" than hit 1.
2. **Contrast at the finisher:** the finisher changes *family* as well as size: lower body, a tail, maybe a whoosh with more air, and the victim's reaction vocal.
3. **Silence budget:** the pause the owner set after a combo (1.1 s, 2026-10-25) is part of the phrase. The finisher's tail should mostly fill it and end before the next string.

Mortal Kombat 1's designers noted their game is so fast that sounds have very little time to "speak"; short, dense hits are a necessity, not a style choice, when hits arrive every few frames.

## Application to Smash Universe
Proposed string (per hero, T0 to T2):

| Hit | Whoosh | Impact | Speed offset | Level | Tail |
|---|---|---|---|---|---|
| M1-1 | short | T0 variant | x0.98 | 0 dB | <120 ms |
| M1-2 | short | T0 variant | x1.00 | 0 dB | <120 ms |
| M1-3 | slightly longer | T0 variant, brighter | x1.03 | +0.5 dB | <150 ms |
| M1-4 (finisher) | long, airy | T2 composite + hero sweetener | x1.00 | +2 to +3 dB | 0.5-0.9 s, ends inside the 1.1 s pause |

- The escalation offset is deterministic (hit index), applied *on top of* the small random offset from [05 Pitch and volume randomization](05%20Pitch%20and%20volume%20randomization.md), with the random range reduced to +/-2% so the steps stay audible.
- Only the finisher may carry a hero signature layer; signature layers on every hit fatigue fast.
- Victim pain vocals: none on M1-1 to M1-3 (they would overlap), one short reaction on the finisher, rate-limited per victim ([45 Bark system](45%20Bark%20system%20triggers%20cooldowns%20pools.md)).

## Failure checklist
- [ ] All four hits identical in pitch and level.
- [ ] Finisher only louder, not different in family.
- [ ] Finisher tail runs into the next string.
- [ ] A signature sweetener on every M1.
- [ ] Pain vocal on every hit.
- [ ] Escalation so steep that hit 3 already sounds like a finisher.

## Sources
- [A Sound Effect: Mortal Kombat 1 audio](https://www.asoundeffect.com/mortal-kombat-1-game-audio/): read via fetch summary (faster game, little time for sounds to speak).
- Track A: [A25 Combo strings and repetition control](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/25%20Combo%20strings%20and%20repetition%20control.md).
- Owner preferences (1.1 s post-combo pause, short punch tails).

## Evidence limits
The escalation offsets are proposals; no published fighting-game spec was found for per-hit pitch steps.

## Next exercise
Record two versions of one hero's string, flat and escalated, and play them five times each in random order to a listener. Ask which "feels like it builds". Keep the escalated version only if it wins clearly.

Related: [Index](INDEX.md) · [03 Weight tiers](03%20Weight%20tiers%20matched%20to%20hitstop.md) · [06 Shuffle selection](06%20Shuffle%20selection%20and%20anti-repeat.md) · [R1 Recipes](R1%20Recipes%20per%20move%20tier.md)
