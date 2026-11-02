---
title: "Exploring design space across many kits"
tags: [research, design, roster, kit-design]
date: 2026-10-25
status: research-complete-implementation-false
---
# Exploring design space across many kits

**Purpose.** Keep 60 to 140 hero kits from collapsing into the same handful of moves with different VFX, while cutting options that add complexity but no decisions.

## Mechanism
Sirlin's two rules pull in opposite directions on purpose:
- **Explore the design space.** Touch as many corners of the possible as you can (range changes, delayed effects, moves that punish switching or dashing). Varied effects make relative value hard to calculate, so each option is useful *somewhere*, and players can express a style. This also protects against dominant moves, because there is no single axis on which one move is strictly better.
- **Omit needless options.** Like Strunk and White's "omit needless words", every move should earn its place. He notes Marvel vs Capcom 2 had 54 characters with perhaps 10 viable in tournaments, against Super Street Fighter 2 Turbo's 16 with almost all viable.

Ian Schreiber's cost-curve idea (Game Balance Concepts Level 3) gives the arithmetic side: when effects are comparable ("transitive"), each benefit can be priced against costs on one curve. When they are not, varied effects are judged situationally.

## Application to Smash Universe
Axes to vary across kits, beyond damage and cooldown:
- **Space**: push, pull, wall, zone, teleport, vertical control.
- **Time**: delayed detonation, charge (green), lingering field.
- **Information**: reveal, stealth, decoy.
- **Tempo**: cooldown reset on hit, ability that only works after a parry.
- **Resource**: health cost, ultimate charge gain or drain.
- **Target rules**: hits only airborne, only blocking, only the last attacker.

Process for each new hero: list its four abilities on these axes. If all four sit on "damage at range X", the hero is a reskin. If one axis is untouched by the whole roster, that is free design space for the next hero.

Cut rule: an ability with under about 5% of the hero's ability uses after a month, and no situational case in the [risk ledger](03%20Risk%20and%20reward%20ledger%20for%20every%20move.md), is a candidate for rework.

## Failure checklist
- [ ] Ten heroes have a forward-dash punch as X.
- [ ] A hero's identity is only colour and VFX.
- [ ] A new exotic effect has no counter (new design space without a Yomi layer).
- [ ] Complexity added to an onboarding hero (free Commons should stay readable).
- [ ] Moves no one uses stay forever.

## Sources
- Sirlin, Part 2: Viable Options (explore the design space; wheat from the chaff): https://www.sirlin.net/articles/balancing-multiplayer-games-part-2-viable-options. Read in full.
- Ian Schreiber, Game Balance Concepts Level 3, transitive mechanics and cost curves: https://gamebalanceconcepts.wordpress.com/2010/07/21/level-3-transitive-mechanics-and-cost-curves/ (downloaded; headings and cost-curve framing used).
- Local: [Heroes and ultimates](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/INDEX.md).

## Evidence limits
The axis list is an original synthesis. The 5% cut threshold is a suggestion and needs data.

## Next exercise
Plot the 60 released heroes' X abilities on the six axes and count duplicates.

Related: [Track L index](INDEX.md) · [08 Archetypes](08%20Character%20archetypes%20for%20a%2060-hero%20roster.md) · [17 Roster math](17%20Roster%20size%20and%20matchup%20math.md) · [Novelty versus learned combat language](../../Development%20Studies/Game%20design/Novelty%20versus%20learned%20combat%20language.md)
