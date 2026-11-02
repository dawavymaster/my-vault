---
title: Weight tiers matched to hitstop
tags: [research, audio, impact, hitstop, tiers]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Weight tiers matched to hitstop

**Purpose:** tie each SMASH hit class to one audio weight tier, so the sound never claims more (or less) than the freeze, shake and reaction show.

## Mechanism
Sight and sound fuse into one event when they agree. Mortal Kombat 1 scales impacts to damage and to the visual reaction. Sakurai's Smash hitstop scales the freeze with the attack's power and caps it, so strong moves don't stall a free-for-all. The audio equivalent: as the freeze grows, the body gets lower and longer and the tail bigger, but loudness grows far less than drama. A finisher that is twice as dramatic should be perhaps 2-3 dB louder, not 10.

The freeze is an audio window. During a 3-12 frame hitstop the picture is still, so the transient and the start of the body fill the gap. The tail should *start* during the freeze and carry past the release, so the release feels like energy leaving rather than a restart.

## Application to Smash Universe
Track A proposes the freezes ([A05 Hitstop and hit vibration](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md)). Matching audio tiers:

| Tier | Hit class (Track A) | Freeze | Body | Tail | Relative level | Variants |
|---|---|---|---|---|---|---|
| T0 | M1 1-3 (light) | 3-4 f | 40-80 ms mid thump | under 150 ms, dry | 0 dB reference | 4-6 |
| T1 | boosted M1 / medium (14-25) | 5-6 f | 60-120 ms | 200-400 ms, small debris | +1 to +2 dB | 3-4 |
| T2 | M1 finisher, heavy X/C/V hit (26+) | 7-9 f | 100-200 ms, low | 0.5-1.2 s, debris + low swell | +2 to +4 dB | 2-3 |
| T3 | G ultimate / cinematic | up to 12 f | 200 ms+, sub-weighted | 1.5-3 s, world reaction | +3 to +5 dB with others ducked | 1-2, authored per hero |

Rules:
- Knockdown-coded booms are reserved for G (owner rule, 2026-10-12). X/C/V heavy hits may use T2 weight but never a fall/slam-to-ground layer.
- The owner asked for "very short tail" on punches (2026-10-12): T0 tails stay under ~150 ms.
- T3 gets its size by **ducking everything else** ([35 Sidechain ducking](35%20Sidechain%20ducking%20with%20AudioCompressor.md)), not raw gain.
- A blocked hit drops one tier and swaps the body for a guard sound ([04 Outcome vocabulary](04%20Outcome%20vocabulary%20hit%20whiff%20block%20parry.md)).

## Failure checklist
- [ ] A T2 sound on every M1 (the Battle Beast "sledge + grounder" case removed 2026-10-25; see [39 Annoyance audit](39%20Annoyance%20audit%20and%20the%20Battle%20Beast%20lesson.md)).
- [ ] Tier chosen by hero size instead of hit class.
- [ ] Finisher more than ~4 dB louder than the light hit before it.
- [ ] Tail starts after the freeze releases (dead air during the freeze).
- [ ] A non-G move sounds like a knockdown.

## Sources
- [Source Gaming translation of Sakurai's hitstop column](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/): read via fetch summary (freeze scales with power and is capped; no audio content).
- [A Sound Effect: Mortal Kombat 1 audio](https://www.asoundeffect.com/mortal-kombat-1-game-audio/): read via fetch summary.
- Track A hitstop table (vault, linked above).

## Evidence limits
Durations and dB offsets are proposals derived from the matching principle; no SMASH listening test has been run.

## Next exercise
In an offline place, play T0, T1 and T2 candidates against the Track A freezes on two dummies at normal speed. Ask whether each hit sounds exactly as strong as it looks. Adjust body length and tail first, gain last.

Related: [Index](INDEX.md) · [02 Impact anatomy](02%20Impact%20anatomy%20transient%20body%20tail.md) · [11 Audio sync](11%20Audio%20sync%20with%20hitstop%20and%20confirmation.md) · [R1 Recipes per move tier](R1%20Recipes%20per%20move%20tier.md)
