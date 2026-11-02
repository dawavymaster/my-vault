---
title: "Endlag and whiff punishment"
tags: [research, battlegrounds, genre, endlag, recovery, punish, deep-dive]
date: 2026-10-25
---
# Endlag and whiff punishment

**Purpose.** Explain how the genre uses recovery time ("endlag") to make misses costly, and how SMASH abilities should declare it. Read this when an ability feels spammable or a hero feels unpunishable.

## Mechanism, in my words
JJS defines endlag as a short stun after using a move or M1, which gives the opponent a window to punish a miss. Its length depends on the move: some moves have endlag even when they land, some have none even when blocked. The fighting-game glossary calls the same thing **recovery** and the punish a **whiff punish**.

How the genre uses it, from patch notes and wiki entries:
- **Different endlag for hit, block and miss.** JJS patches change these separately: "decreased Homerun's hit endlag", "decreased Elbow Drop's endlag on miss", "decreased Sky Distortion's endlag when hitting a blocking enemy while on the ground".
- **Blocked M1s double the attacker's endlag** (JJS), the basic block reward.
- **Feints and cancels skip endlag** (Vessel's Combat Instincts, Deepwoken feints), and that's why they are limited by cooldowns.
- **Missing a big move is a disaster on purpose.** Deepwoken: a missed uppercut or vent leaves you immobilised.

## Application to Smash Universe
- **Proposal:** each X/C/V ability in the SMASH combat config declares four numbers: startup, active, recovery-on-hit, recovery-on-miss (and optionally recovery-on-block). Balance passes then become "add 0.1 s miss recovery to C" instead of guesswork.
- Big committal abilities (lunges, grabs, charged beams) need visible recovery poses so the opponent can see the window. Track A has pose ledgers for recovery frames: [A R6 combat animation](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/INDEX.md).
- Recovery must never become a control-denying stun on the defender; it only limits the attacker.

## Failure checklist
- [ ] An ability has the same recovery whether it hits or misses.
- [ ] The recovery pose looks like the idle, so the defender can't see the window.
- [ ] A cancel removes recovery without any cooldown cost.
- [ ] Recovery is long but the attacker is so far away that nobody can punish it (pushback hides it).

## Sources
- JJS Mechanics tab, Endlag: https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- JJS Update Log V1.81-V1.83 (separate hit, miss and block endlag changes): https://jujutsu-shenanigans.fandom.com/wiki/Update_Log/V1.90_to_V1.81
- Deepwoken Combat page (missed uppercut, missed vent): https://deepwoken.fandom.com/wiki/Posture
- Glossary: Recovery, Whiff Punish, Pushback, Frame Advantage: https://glossary.infil.net/

## Evidence limits
Patch notes give directions of change, not values.

## Next exercise
Pick five SMASH abilities known to feel spammy (ask the owner) and record their current recovery on hit and miss from config; propose one miss-recovery change each.

Related: [Track G index](INDEX.md) · [12 M1 anatomy](12%20M1%20four-hit%20chain%20anatomy.md) · [28 Feints and cancels](28%20Feints%20and%20cancels.md) · [50 Balance patterns](50%20Balance%20patterns%20read%20from%20patch%20notes.md)
