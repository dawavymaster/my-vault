---
title: "The escape resource economy"
tags: [research, battlegrounds, genre, escape, evasive, resource, comeback, deep-dive]
date: 2026-10-25
---
# The escape resource economy

**Purpose.** Explain why the genre charges escapes from damage (not just time), and what that teaches about any limited defensive resource in SMASH. Read this when designing any meter that the defender spends.

## Mechanism, in my words
JJS's evasive bar is a small economy with four inputs:
- **Taking damage fills it.** Above 50 HP, about 77 damage taken fills it; at or below 50 HP, damage taken fills it 23 % faster (62.5 needed).
- **Dealing damage fills it too,** but slower: 200 dealt above 50 HP, 100 at or below.
- **Being abused fills it.** A downslam on a ragdolled target or an uppercut/neutral M1 on wake-up gives the victim 20 %.
- **Kills and bursts fill it completely.**

Spending it: side dash while ragdolled (and only then). Attackers can force a waste with moves that disable evasive, or by baiting the dash with a feint.

Design effects:
- The **losing player gets escapes sooner** (a built-in comeback).
- **Over-extending feeds the victim:** the more you combo, the closer they get to escaping.
- **It's visible** (a bar next to the special cooldown), so the attacker can plan around it.
- TSB is simpler (a 30 s timer, per one guide). Timers are easier to learn but don't respond to the situation.

Deepwoken's tempo works similarly: gained by hitting or being hit, decaying over time, spent on a vent that can be parried. Blox Fruits' Instinct dodges are charge-based with long recharge.

## Application to Smash Universe
SMASH doesn't need a knockdown escape (no M1 knockdowns). But the same economy fits other SMASH needs:
- **The proposed anti-gank burst** ([22](22%20Anti-team%20burst%20and%20third-party%20rules.md)) should charge from damage taken from multiple attackers, not from time.
- **Ultimate charge** in SMASH comes only from damage dealt. **Proposal to test:** give a small share of ultimate charge for damage taken (e.g. 25 % of the dealt rate), so a player who is losing still gets a cinematic eventually. This is a comeback dial; it changes the economy, so it needs owner approval.
- Any defender resource must be shown in the HUD for the owner and visible to the attacker in some form.

## Failure checklist
- [ ] A defensive resource refills on a timer so fast it is always available.
- [ ] A comeback mechanic is so strong that winning players are punished for playing well.
- [ ] The resource is invisible to the attacker.
- [ ] Bots farm the resource by taking damage from each other.

## Sources
- JJS Mechanics tab (evasive bar numbers): https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- JJS Tips & Techs (ragdoll cancel usage and baiting): https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs
- TSB guide (30 s): https://games.gg/roblox/guides/the-strongest-battlegrounds-combat-guide/
- Deepwoken Combat page (tempo, vent): https://deepwoken.fandom.com/wiki/Posture
- Blox Fruits Instinct: https://blox-fruits.fandom.com/wiki/Instinct
- Glossary: Comeback Mechanic, Burst: https://glossary.infil.net/
- SMASH: [Ultimates and cutscenes system](../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md) (UltimateCharge172 grants charge only from confirmed damage)

## Evidence limits
The JJS numbers are wiki figures; their accuracy after recent patches is unknown.

## Next exercise
From a 10-minute FFA log, compute each player's damage dealt and taken, then simulate how many extra ultimates the bottom half would get with 25 % taken-damage charge. Report the change for top and bottom players.

Related: [Track G index](INDEX.md) · [07 Escape matrix](07%20Matrix%20-%20escape%20mechanics.md) · [31 Charge rules](31%20Awakening%20charge%20rules.md) · [22 Anti-team burst](22%20Anti-team%20burst%20and%20third-party%20rules.md)
