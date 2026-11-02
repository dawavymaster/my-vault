---
title: Shuffle selection and anti-repeat
tags: [research, audio, variation, luau, random-container]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Shuffle selection and anti-repeat

**Purpose:** pick which variant of a sound to play so no two consecutive plays are identical and the pool cycles evenly.

## Mechanism
Wwise's Random Container offers two modes. **Standard** picks with equal (or weighted) chance every time, so the same file can repeat. **Shuffle** removes each played file from the pool until all have played, which guarantees no repeats inside one cycle. Weights let a designer make a rare variant (for example a crunchier hit) appear 1 time in 10. Wwise also lets you forbid the last N played items from being picked again, which matters at the cycle boundary where shuffle could otherwise play the same file twice in a row.

Insomniac built over 200 web-shot sounds for Marvel's Spider-Man so the most frequent action never fatigued; the frequency of an action decides how many variants it deserves.

## Application to Smash Universe
A tiny Luau "shuffle bag" per sound family is enough; no middleware is needed. Logic in words:
1. Keep a list of asset IDs for the family and an index.
2. When the list is exhausted, shuffle it (Fisher-Yates), and if the new first item equals the last one played, swap it with a random other item.
3. Return the next ID.

Variant counts by frequency (proposal):

| Event | Plays per minute in a busy fight | Variants |
|---|---|---|
| M1 whoosh | 60+ | 4-6 |
| M1 impact T0 | 40+ | 4-6 |
| Footsteps (per hero) | 100+ | 6-8 |
| Block | 10-20 | 3-4 |
| X/C/V signature hit | 2-6 | 2-3 |
| G ultimate hit | under 1 | 1 authored |
| Effort grunts | 20+ | 4-6 per category |

Keep one bag per *listener per family*, on the client. The server only says "hit tier T0 by hero X at position P"; each client picks its own variant. This avoids sending asset IDs over the network and keeps bags independent.

Voice lines already use a 50/50 alternate take (`HeroVO_<Hero>_<Kind>_2`, 2026-10-21). With only two takes, a shuffle bag of two gives strict alternation, which is better than a coin flip that can repeat three times.

## Failure checklist
- [ ] Pure `math.random` selection (repeats happen often with small pools).
- [ ] Same bag shared across heroes (one hero's spam changes another's sequence; harmless but wasteful).
- [ ] Variant files differ in loudness by more than ~1.5 LU (one variant sticks out).
- [ ] Variant files differ in weight or tier (a "rare crunchy" variant that sounds like a finisher).
- [ ] Server chooses the variant and replicates the ID (wasted bandwidth).

## Sources
- [Wwise Help: Creating Random Containers](https://www.audiokinetic.com/en/library/2025.1.12_9287/?source=Help&id=creating_random_container): read (standard vs shuffle, weights, fighting-game example).
- [A Sound Effect: Marvel's Spider-Man sound](https://www.asoundeffect.com/marvels-spider-man-sound/): read via fetch summary (200+ web-shot sounds to prevent fatigue).
- Vault: [Hero voice lines](../../SMASH%20Production/Hero%20voice%20lines.md) (alternate take rule).

## Evidence limits
The "avoid last N" Wwise option is recalled from general Wwise knowledge; the fetched page text was truncated before that section. Variant counts are proposals.

## Next exercise
Write the shuffle bag as a ModuleScript in an offline place with a 1,000-draw self-check that asserts no immediate repeats and an even count per item (each within 10% of the mean).

Related: [Index](INDEX.md) · [05 Pitch and volume randomization](05%20Pitch%20and%20volume%20randomization.md) · [07 M1 string escalation](07%20M1%20string%20escalation%20without%20fatigue.md) · [Variation without changing threat meaning](../../Development%20Studies/Audio/Variation%20without%20changing%20threat%20meaning.md)
