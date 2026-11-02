---
title: "Frame advantage as a design lever"
tags: [research, design, balance, frame-data, combat]
date: 2026-10-25
status: research-complete-implementation-false
---
# Frame advantage as a design lever

**Purpose.** Use plus/minus timing as a balance tool, not only an animation number, so each M1 and ability has a clear consequence when it hits, is blocked or misses. The raw frame tables and R6 animation budgets already live in Track A; this note covers the design decisions built on them.

## Mechanism
After any contact, ask who can act first:
- If the attacker recovers before the defender leaves hitstun or blockstun, the attacker is **plus** and keeps the initiative.
- If the defender recovers first, the attacker is **minus**.
- If the defender is free early enough to land a guaranteed hit, the move is **unsafe** (punishable).
- A **frame trap** is a plus move followed by a gap shorter than the defender's fastest button, catching anyone who presses during it.

The genre's rule of thumb: strong outcomes (big damage, launch, knockdown) are paid for with risk (minus on block, long recovery on whiff). Small safe moves keep initiative but do little.

Arithmetic: advantage = defender's remaining stun - attacker's remaining recovery, measured from contact. At 60 fps one frame is about 16.7 ms.

## Application to Smash Universe
Use the owner's fixed numbers as the frame of reference ([Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)):
- **M1 hitstun 0.3 s.** For a string to link, the next M1's startup must fit inside what remains of hitstun after the attacker's recovery. If recovery after contact is 0.15 s, the attacker is +0.15 s, enough for a fast M1. If the next startup is longer than the advantage, the defender can block or parry between hits. A deliberate gap is a design choice; an accidental one is a bug.
- **Finisher on the 4th hit, then a 1.1 s pause.** The pause makes the attacker heavily minus after a full string, which hands the turn back. Check that a *blocked* finisher is also punishable by a fast M1, otherwise blocking a string never pays.
- **Parry stun 0.35 s.** A parried attacker should be minus by more than the parrier's M1 startup, so a parry always converts into at least one hit. If not, parry carries risk with no reward.
- **X/C/V grab freeze cap 0.35 s.** After release the grabber must not be plus enough to start a guaranteed second grab, or alternating attackers recreate the endless lock the owner banned.
- **Hitstop** adds weight without changing advantage when both fighters freeze equally (see [Track A 05](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md)).

Record these per move in the [balance spreadsheet](27%20Balance%20spreadsheet%20template.md) columns "on hit", "on block", "on whiff".

## Failure checklist
- [ ] A move is plus on block *and* high damage *and* fast, so nothing else is worth using.
- [ ] A blocked full M1 string cannot be punished.
- [ ] A successful parry does not guarantee a follow-up.
- [ ] Two attackers can alternate grabs into a loop.
- [ ] A one- or two-frame window was designed, then network latency erased it. Design SMASH advantages in tenths of a second, not single frames.
- [ ] The animation's visible recovery and the server's actual recovery disagree.

## Sources
- Infil, *Fighting Game Glossary* (entries Frame Advantage, Plus, Minus, Safe, Unsafe, Frame Trap, Punish, Whiff Punish, Hitstop, Startup, Recovery): https://glossary.infil.net/ (read through its JSON data file).
- SmashWiki, Hitstun: https://www.ssbwiki.com/Hitstun (downloaded, skimmed).
- Local: [Track A 02 Frame budgets](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/02%20Frame%20budgets%20and%20fighting-game%20frame%20data.md), [Track A 03 Startup active recovery](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/03%20Startup%20active%20recovery%20as%20a%20body%20contract.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
Roblox round-trip latency commonly sits somewhere around 50 to 150 ms, but that is a general expectation, not a SMASH measurement. Actual M1 startup and recovery constants were not read from the live scripts in this session.

## Next exercise
In a future authorised read-only session, read the M1 timing constants from the combat module, fill the on-hit / on-block column for one hero, and check the four rules above on paper.

Related: [Track L index](INDEX.md) · [03 Risk and reward](03%20Risk%20and%20reward%20ledger%20for%20every%20move.md) · [14 Combo length](14%20Combo%20length%20hitstun%20and%20escape%20in%20FFA.md) · [Track A 25 Combo strings](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/25%20Combo%20strings%20and%20repetition%20control.md)
