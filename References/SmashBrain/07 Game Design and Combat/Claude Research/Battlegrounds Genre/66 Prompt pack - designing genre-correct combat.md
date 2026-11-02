---
title: "Prompt pack: designing genre-correct combat for Smash Universe"
tags: [research, battlegrounds, genre, prompt-pack, claude, combat-design]
date: 2026-10-25
---
# Prompt pack: designing genre-correct combat for Smash Universe

**Purpose.** Ready-to-paste prompts that make Claude (or a helper) design SMASH combat that feels right to battlegrounds players while obeying SMASH's dated rules. Read this before briefing any combat design task.

## How to use
Paste the **base brief** first, then one task prompt. Replace the angle brackets. Prompts are written so the output is a proposal with numbers and tests, never a live change.

## Base brief (always include)
```
You are designing combat for Smash Universe, a Roblox superhero arena brawler (R6 blocky heroes, M1 4-hit chain, F block with parry timing, Q hero-styled dash, X/C/V abilities, G cinematic ultimate).
Before answering, read: SmashBrain/99 Vault Administration/Rules/Owner preferences.md, then 07 Game Design and Combat/Claude Research/Battlegrounds Genre/01, 61, 62, 63 and 65.
Hard rules (dated owner rules override everything else):
- Only G abilities may stun or knock down. M1s and X/C/V never knock down.
- M1 hitstun 0.3 s; parry stun 0.35 s; X/C/V grab/pull freezes capped at 0.35 s (Spider-Man X carry-and-pin is a named exception; its launch is knockback, not knockdown); 1.1 s pause after a full M1 string; no endless lock when attackers alternate.
- Q is a movement dash in the hero's own style, 2 s cooldown, never deals damage; grapple heroes always grapple; speedsters keep their side ability.
- No RMB abilities.
- VFX are spatial non-mesh (particles, beams, trails, flipbooks) except Green Lantern constructs; no blinding white, no heavy bloom, nothing that blocks the screen.
- Approved BZ1 locomotion is not changed by combat work.
Genre expectations to satisfy (Track G): F/Q/G keys, a readable windup on every threat, a counter for every option, visible states, short fights, escape from ganging up, spectacle within a budget.
Output must include: the design, a number table (startup, active, recovery on hit/miss/block, cooldown, attack tag, armor windows), which genre note each choice comes from, which owner rule it touches, a failure checklist, and one test that could prove it wrong. Mark anything needing an owner decision.
```

## Task prompts
**1. New hero kit**
```
Design <HERO>'s X, C and V for SMASH. Give each a role (approach, extender, launcher, block-beater, counter, projectile, utility; Track G 51), an attack tag (Track G 17), a readable tell (Track G 41, 42) and the numbers table. The kit must include an approach and a way to beat block. Write the hero's bread-and-butter combo that links inside the 0.3 s M1 hitstun (Track G 29). Explain how the G cinematic's targeting startup can be dodged (Track G 32).
```
**2. Port a genre mechanic**
```
A player suggested "<MECHANIC> from <TSB/JJS/HBG>". Using Track G 64 (slot mapping), 62 (avoid list) and 63 (G-only reconciliation), say which SMASH slot it belongs in, whether it breaks a dated rule, and a version that fits. Give numbers from Track G 65 as starting points and the single test that would decide it.
```
**3. Defense pass**
```
Review SMASH's block, parry and Q dash as a system using Track G 05, 15, 16, 19 and 28. Identify the safest option and the option with no counter. Propose at most three changes, each with numbers, the owner rule it touches, and a 10-minute test.
```
**4. FFA fairness pass**
```
Design anti-ganging and kill-credit rules for SMASH FFA using Track G 22, 36 and 54. No new stun or knockdown. Include the visual tell for every client, bot behaviour, and the log fields needed to measure ganging before and after.
```
**5. Ultimate pacing**
```
Using Track G 08, 31 and 32, propose ultimate charge rules (sources, bot rate, hero switching, comeback share) to reach about one G per average player per 5-minute round. Show the arithmetic and what to log in one test round.
```
**6. Onboarding and first match**
```
Using Track G 11, 46 and 47, design a new player's first five minutes from PLAY to first KO, including tutorial skip for veterans, bot behaviour toward new players and the badges/analytics to measure it.
```

## Failure checklist
- [ ] The brief was sent without the hard rules block.
- [ ] Output has no number table or no test.
- [ ] Output recommends a live change instead of a proposal.
- [ ] Output cites a genre game's behaviour without a Track G note.

## Sources
Built from Track G notes 01-65 and [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md). Format follows [F Prompting and review](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/INDEX.md) helper-brief practice.

## Evidence limits
The prompts haven't been run and scored yet.

## Next exercise
Run task prompt 1 for one Common hero with a fresh helper, then score its output with [67](67%20Prompt%20pack%20-%20reviewing%20a%20kit%20against%20the%20genre.md); revise the base brief wherever the helper broke a rule.

Related: [Track G index](INDEX.md) · [67 Review prompt pack](67%20Prompt%20pack%20-%20reviewing%20a%20kit%20against%20the%20genre.md) · [65 Tuning sheet](65%20Proposed%20tuning%20sheet%20to%20test.md) · [A prompt pack](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/INDEX.md)
