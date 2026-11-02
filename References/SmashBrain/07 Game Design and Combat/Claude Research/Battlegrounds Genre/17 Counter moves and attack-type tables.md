---
title: "Counter moves and attack-type tables"
tags: [research, battlegrounds, genre, counter, damage-types, deep-dive]
date: 2026-10-25
---
# Counter moves and attack-type tables

**Purpose.** Show how JJS keeps counter moves fair by tagging every attack with a type, and how SMASH could use the same tags for counters, parries and card colours. Read this before giving any hero a counter or reflect move.

## Mechanism, in my words
JJS sorts attacks into five damage types plus an untyped "special" category: **melee, bullet, swarm, explosion, domain**. Each counter move then declares, per type, whether it **counters** (evades and strikes back), only **evades/blocks**, or **can't** handle it. Examples from the wiki table:
- Vessel's Manji Kick counters melee and bullets, but not swarm, explosion or domain.
- Mahoraga's Parry counters melee, bullet, swarm and explosion, not domain.
- Several counters only handle melee.
- Two big moves are listed as uncounterable by anything despite being explosion-type.

The same tags drive Mahoraga's "Adaptation" mechanic (adapting to damage types). The tags give players a clear rule ("can I counter this?") and give designers a balancing dial: a counter that beats everything is broken; one that beats only melee is a read.

A counter in JJS also **disables the attacker's ragdoll cancel**, so landing a counter guarantees a payoff.

## Application to Smash Universe
SMASH already has an informal type system: ability cards are blue (ranged), red (close up) and green (hold and release) (owner 2026-10-10). `basicAttack197` separates damage category from parryability and block type.
- **Proposal:** formalise a small set of attack tags in the combat config: `melee`, `projectile`, `beam`, `area`, `grab`, `cinematic` (G). Each ability declares one. Then parry, block, counters and reflects can all read the same tag.
- Counter heroes (proposed: Daredevil, Captain America, Black Panther) declare which tags they answer, e.g. Captain America's shield deflects `projectile` and `beam` but not `grab`.
- G cinematics stay uncounterable (they are the game's highest promise) but must have an answerable startup ([32](32%20Awakening%20startup%20invulnerability%20and%20cinematics.md)).
- Show the tag subtly on the ability card next to the colour, so players learn what beats what.

## Failure checklist
- [ ] A counter answers every tag.
- [ ] Tags exist in code but players can't see them.
- [ ] A counter's strike-back stuns past 0.35 s or knocks down.
- [ ] Card colours and tags disagree (a "close up" red card that is actually a projectile).

## Sources
- JJS Mechanics tab (Counters, Damage Types): https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- JJS Characters (counter moves by kit): https://jujutsu-shenanigans.fandom.com/wiki/Characters
- SMASH: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (ability card colours), [Game overview](../../SMASH%20Systems/INDEX.md) (basicAttack197 note)

## Evidence limits
The JJS table is a wiki transcription and lists 16 counters; their exact windows aren't all published.

## Next exercise
Tag every X/C/V ability of the 60 released heroes with one of the six proposed tags in a spreadsheet, and flag any that don't fit; the misfits show where the tag set is wrong.

Related: [Track G index](INDEX.md) · [16 Perfect block vs parry vs counter](16%20Perfect%20block%20parry%20and%20counter%20compared.md) · [51 Kit patterns](51%20Character%20kit%20design%20patterns.md) · [27 Move variants](27%20Move%20variants%20and%20on-card%20tooltips.md)
