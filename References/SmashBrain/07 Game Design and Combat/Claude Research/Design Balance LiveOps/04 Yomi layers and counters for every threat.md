---
title: "Yomi layers and counters for every threat"
tags: [research, design, balance, counterplay]
date: 2026-10-25
status: research-complete-implementation-false
---
# Yomi layers and counters for every threat

**Purpose.** Make sure every strong SMASH option has an answer, and that answer has its own answer, so fights are about reading the opponent rather than about who presses the dominant button.

## Mechanism
Sirlin's "Yomi layers" (yomi: reading the opponent's mind):
- Layer 0: you use a strong move; the opponent does nothing about it.
- Layer 1: the opponent counters it because they expect it.
- Layer 2: you counter their counter.
- Layer 3: they counter that.

Designers usually need to build only up to layer 3, because layer 4 wraps around: the original strong move beats the layer-3 response. His Street Fighter HD Remix example: Honda's long torpedo against Ken's fireballs gets a short torpedo that breaks fireballs; Ken beats that by waiting and sweeping; the long torpedo beats the wait. If a situation lacks a layer, a dominant move is probably hiding there.

## Application to Smash Universe
SMASH already has a defensive triangle: **M1 pressure** is stopped by **block**, block is beaten by a **grab or guard-break X/C/V**, and **parry** catches a predictable M1 or ability. Check that each hero's kit adds layers instead of skipping them:
1. Name the hero's strongest threat (often a red close ability or a grab).
2. Name the defender's answer (block, parry, Q dash away, a ranged poke).
3. Name the attacker's answer to that (delay, grab, cancel to bait, wait out the 2 s Q cooldown).
4. Confirm the original threat beats step 3.

If step 2 is empty, the threat is unanswerable: add a tell, make it blockable, or allow a dash escape. If step 3 is empty, the defensive answer is dominant and attacking becomes pointless.

Bots set the layer a new player meets first. [Arena AI](../../SMASH%20Systems/Arena%20AI.md) bots "sometimes time parries" (owner 2026-10-11). Too high a parry rate and M1s feel useless; too low and players never learn parry exists.

## Failure checklist
- [ ] A grab cannot be escaped, blocked, dashed or punished on whiff.
- [ ] Parry has no downside on a wrong guess, so it is always correct.
- [ ] Q dash is invulnerable and on a 2 s cooldown, so it answers everything.
- [ ] A blue ranged ability out-ranges every answer and can be repeated from safety.
- [ ] Bots parry on reaction with near-perfect timing instead of on a read.

## Sources
- Sirlin, Part 2: Viable Options (Yomi layer 3, local vs global balance, checkmate situations): https://www.sirlin.net/articles/balancing-multiplayer-games-part-2-viable-options. Read in full.
- Infil glossary entries Mixup, Conditioning, Throw, Throw Tech: https://glossary.infil.net/
- Local: [Arena AI](../../SMASH%20Systems/Arena%20AI.md), [Q dash](../../SMASH%20Systems/Q%20dash.md).

## Evidence limits
The triangle is how the vault describes SMASH combat; the guard-break code path was not verified in this session.

## Next exercise
Draw the layer table for the three free Commons new players meet first (Spider-Man, Batman, Green Arrow). Repeat for the three most-picked heroes once pick data exists.

Related: [Track L index](INDEX.md) · [03 Risk and reward](03%20Risk%20and%20reward%20ledger%20for%20every%20move.md) · [12 Counter-matchups](12%20Counter-matchups%20without%20special-case%20fixes.md) · [32 Bot difficulty](32%20Bot%20difficulty%20through%20tokens%20and%20accuracy.md)
