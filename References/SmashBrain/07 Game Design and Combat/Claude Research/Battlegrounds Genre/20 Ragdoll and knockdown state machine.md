---
title: "Ragdoll and knockdown state machine"
tags: [research, battlegrounds, genre, ragdoll, knockdown, state-machine, deep-dive]
date: 2026-10-25
---
# Ragdoll and knockdown state machine

**Purpose.** Lay out the genre's knockdown states precisely, because SMASH's G ultimates do knock down and need the same clarity. Read this before implementing or reviewing any G knockdown.

## Mechanism, in my words (JJS is the most fully documented)
States:
1. **Stun** (standing): from M1s and many moves. Short. You can block or counter during some multi-hit grabs.
2. **Regular ragdoll:** physics knockdown. Its timer starts only when you touch a surface, so being launched high lasts longer.
3. **True ragdoll:** can't be evaded; its timer starts immediately on hit.
4. **Get-up:** you stand instantly when the timer ends and gain about 0.5 s of immunity to melee stun (JJS). HBG: 0.6 s of invulnerability, shown by a white highlight (update 1.1).
5. **Death:** an unescapable ragdoll for a few seconds, then respawn.

Exits from ragdoll: the evasive dash (if the bar is full), directional influence while flying, or waiting. Attacker-side modifiers: "bypasses ragdoll" (the move can hit a ragdolled target), "cannot bypass ragdoll", "No Evasive" (target can't cancel), "semi ragdoll". These tags appear on each JJS ability card on the wiki, which shows how much the genre relies on these states.

The "getup theory" tech (hitting someone on the exact frame they stand, before immunity matters) is listed as outdated on the JJS wiki, which suggests the developers closed that loop.

## Application to Smash Universe
Only G abilities stun or knock down in SMASH. That makes the state machine smaller but every G knockdown must still answer:
- When does the knockdown timer start (on hit or on landing)?
- How long until control returns, and is that within the owner's G intent?
- Is there wake-up protection (proposal: 0.5 s melee-stun immunity with a visible highlight, matching JJS/HBG), so a teammate or third party can't chain M1s on a player who is standing up from someone's ultimate?
- Can other players' abilities hit a knocked-down target (bypass tag), and do they deal reduced damage?
Write these four answers into [Ultimates and cutscenes system](../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md) as a shared contract for every G.

## Failure checklist
- [ ] A G knockdown timer starts on landing, and a high launch makes it last much longer than intended.
- [ ] No wake-up protection: a third party locks the victim after the ultimate.
- [ ] X/C/V abilities apply any of these states (violates G-only).
- [ ] The victim's client and server disagree about when control returns.

## Sources
- JJS Mechanics tab (Health, Endlag, Ragdoll with regular and true types, get-up immunity): https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- JJS Vessel page (ability tags such as "Bypasses Ragdoll", "No Evasive"): https://jujutsu-shenanigans.fandom.com/wiki/Vessel
- JJS Tips & Techs (getup theory marked outdated): https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs
- HBG update log v1.1 (0.6 s get-up invulnerability, white highlight): https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- Glossary: Okizeme, Wakeup, Hard/Soft Knockdown: https://glossary.infil.net/
- SMASH rule: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

## Evidence limits
Wiki descriptions; the 0.5 s and 0.6 s figures were not measured.

## Next exercise
For three released G ultimates, record (a) time from hit to victim control returning, (b) whether a second player can hit the victim during or right after it. Put the results in a table in the ultimates note.

Related: [Track G index](INDEX.md) · [07 Escape matrix](07%20Matrix%20-%20escape%20mechanics.md) · [63 G-only reconciliation](63%20Reconciling%20genre%20knockdown%20with%20the%20G-only%20rule.md) · [32 Ultimate startup](32%20Awakening%20startup%20invulnerability%20and%20cinematics.md)
