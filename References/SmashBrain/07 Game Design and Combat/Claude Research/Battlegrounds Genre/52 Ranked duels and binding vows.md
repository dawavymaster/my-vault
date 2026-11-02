---
title: "Ranked duels and binding vows"
tags: [research, battlegrounds, genre, ranked, duels, elo, modifiers, deep-dive]
date: 2026-10-25
---
# Ranked duels and binding vows

**Purpose.** Describe how the genre runs structured 1v1/2v2 play (rating, lives, rematches, modifiers), as a template for SMASH's hidden Duels and 2v2 modes. Read this before re-enabling or redesigning structured modes.

## Mechanism, in my words
**JJS Duels**
- Parties up to 4; parties only match parties of the same size; optional region-only matchmaking.
- Teams "Sorcerers" and "Curses" spawn on a plain arena with invisible borders, frozen for a 3 s countdown (5 s in ranked).
- Lives: 3 in 1v1, 5 in 2v2+. Win by depleting the other team's lives; on timeout, more lives remaining wins.
- Win and loss screens play the winner's Victory Flash and a text sting.
- **Casual:** two rematch votes allowed because matchmaking isn't skill-based. **Binding Vows:** at the countdown each player is offered three random vows and may pick one: e.g. +10 % HP but your cooldowns and bars are visible to the enemy; 90 % damage for two lives then 125 % on the last; +30 % awakening but forced restrictions on awakening; 120 % damage but lose a random move each respawn; 135 % damage but lose a move after using it twice.
- **Ranked:** no vows; Elo starts at 0; you can't be matched against someone 50+ Elo away; each match moves 1-10 Elo depending on the gap; leaving costs heavily; Elo can't go below 0.

**HBG Ranked:** 100 kills needed; 1v1 ends at 2 deaths; 2v2 teams can't repeat a character; flawless win gives "Plus Ultra" and a badge; monthly top-3 statues.

## Application to Smash Universe
SMASH has a 2D side-view Duels mode ("Injustice mode") with meter, Super Moves and Clashes, currently hidden from the public, plus a hidden 2v2.
- When structured modes return: **lives over timers**, a short countdown, region preference, and rematch votes for casual.
- **Binding Vows as "Hero Oaths"**: a casual-only pre-fight pick of one random trade-off (e.g. +10 % HP but cooldowns visible to the opponent). It reuses existing combat with no new content and gives replay variety; keep every oath inside the G-only rule (no oath grants stuns).
- Ranked: gate behind a KO count, cap rating gaps, punish leaving, and show a weekly top-3 statue in the Hall of Justice.

## Failure checklist
- [ ] Ranked matches new players with veterans.
- [ ] A vow or oath grants control denial outside G.
- [ ] Leaving ranked costs nothing.
- [ ] 2v2 lets both players pick the same hero.

## Sources
- JJS Gamemodes (Duels, Binding Vows, Ranked, Rematches): https://jujutsu-shenanigans.fandom.com/wiki/Gamemodes
- HBG Ranked: https://heroes-battlegrounds.fandom.com/wiki/Ranked
- SMASH: [Duels](../../SMASH%20Systems/Duels.md), [Public release](../../SMASH%20Systems/Public%20release.md)

## Evidence limits
Rules from wikis; matchmaking quality wasn't observed.

## Next exercise
Write a "Hero Oaths" list of six trade-offs that fit SMASH's rules, with the exact stat changes, and check each against the owner's dated combat caps.

Related: [Track G index](INDEX.md) · [11 Modes matrix](11%20Matrix%20-%20modes%20lobby%20and%20matchmaking.md) · [33 Clash minigames](33%20Zone%20ultimates%20and%20clash%20minigames.md) · [53 Custom servers](53%20Custom%20servers%20and%20user-made%20movesets.md)
