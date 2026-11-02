---
title: Counterplay grammar for SMASH abilities
tags: [research, combat, counterplay, balance, hero-identity]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Counterplay grammar for SMASH abilities

**Purpose:** every packet has a "counterplay" section. This note defines the vocabulary, so a hero's counterplay is written as concrete tells and windows rather than "dodge it".

## Mechanism
Fighting games make strong moves fair through four levers, all visible in the sources read for this track:
1. **Tell:** a visible or audible warning. Injustice's Vine Drill has a brief moment where the opponent can jump or dash before the vine erupts ([Injustice wiki, Poison Ivy](https://injustice.fandom.com/wiki/Poison_Ivy)). Black Adam's SMASH X already warns with a gold ground mark.
2. **Commitment:** recovery on whiff or block. MK11 Scorpion's spear is heavily negative on block ([Dashfight](https://dashfight.com/mk11/characters/scorpion-462/guides)).
3. **Conditional success:** the move only works in a state. Vegeta's DBFZ command grab only hits standing opponents ([Dustloop](https://www.dustloop.com/w/DBFZ/Vegeta)); Itachi's SMASH gaze only works if the victim is looking at him.
4. **Interruptibility:** getting hit cancels it. MKX Predator's Smart-Disc is cancelled if he's hit, even on block ([MK wiki, Predator](https://mortalkombat.fandom.com/wiki/Predator)).

## The grammar packets use

| Term | Definition | Example |
|---|---|---|
| **Tell (T)** | What the victim sees/hears before damage, and for how long | "T: 0.5 s gold ring on the ground" |
| **Answer (A)** | The correct defensive action | "A: step off the mark", "A: block", "A: break line of sight" |
| **Whiff cost (W)** | Recovery or cooldown penalty when it misses | "W: 0.6 s recovery, full cooldown" |
| **Punish (P)** | What the defender can do in that window | "P: free M1 string" |
| **Interrupt (I)** | Whether damage during startup cancels it | "I: yes, refund 50%" |
| **Counter-pick (C)** | Archetypes that naturally beat it | "C: counters and reflectors" |

## Rules
- Every X/C/V with range over 20 studs needs a tell of at least 0.2 s or a projectile travel time the victim can see.
- Every G needs a tell of at least 0.8 s (see [01 startup bands](01%20Translating%20fighting-game%20moves%20into%20SMASH%20keys.md)).
- Homing moves need a dodge window: the homing turn rate is capped, or the special-key dash breaks lock.
- Counters (Link's Perfect Guard, Madara's Uchiha Return, Garou's Flowing Counter, Luke's Deflection, Mario's Cape) must have a visible stance and a whiff cost, otherwise they invalidate rushdown heroes.

## Failure checklist
- [ ] A packet's counterplay is "dodge" with no tell duration.
- [ ] A homing move can't be escaped by any movement.
- [ ] A counter stance has no recovery when nothing hits it.
- [ ] A tell is only audible (players on mute or in noisy fights miss it).
- [ ] A tell is drawn in the attacker's colour on dark ground where it can't be seen.

## Sources and what was read
- [Injustice wiki, Poison Ivy](https://injustice.fandom.com/wiki/Poison_Ivy), [MK wiki, Predator](https://mortalkombat.fandom.com/wiki/Predator) via the Fandom API: move notes about avoid windows and cancellation (community wikis).
- [Dashfight MK11 Scorpion](https://dashfight.com/mk11/characters/scorpion-462/guides), [Dustloop Vegeta](https://www.dustloop.com/w/DBFZ/Vegeta): block and conditional properties.

## Evidence limits and next exercise
No playtest data. **Exercise:** for one hero, write T/A/W/P/I/C for all five keys, then have a tester try to answer each from the tell alone; note which tells were missed.

Related: [Track index](INDEX.md) · [03 Archetypes](03%20Archetype%20taxonomy%20for%20the%20roster.md) · [Block and parry outcomes (track A)](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/21%20Block%20guard%20impact%20and%20parry%20outcomes.md)
