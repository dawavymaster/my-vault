---
title: Shared core plus hero sweeteners
tags: [research, audio, character-identity, asset-budget]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Shared core plus hero sweeteners

**Purpose:** give 40+ heroes distinct sound without authoring 40 complete sound sets, by layering a small hero-specific "sweetener" on a shared core.

## Mechanism
Mortal Kombat 1 uses shared core impacts and blocks for simple punches and kicks, and custom sounds for weapons, magic and special moves; character-specific design is layered on top of the shared categories. Each character has a "sonic profile" built from their moveset (Sub-Zero's ice, Shang Tsung's skull fire). Marvel's Spider-Man 2 built separate sets for Peter and Miles from the ground up, including punches and web thwips, because the two had to feel different in play.

The economic rule: the more often a sound plays, the more it should be **shared and neutral**; the rarer and more dramatic it is, the more it should be **unique**.

## Application to Smash Universe
Three layers of uniqueness:

| Layer | Shared or unique | Examples |
|---|---|---|
| Core | shared by weight class ([08 Speed versus heavy](08%20Speed%20heroes%20versus%20heavy%20heroes.md)) | M1 whoosh and T0 impact, block, footsteps base |
| Sweetener | unique per hero, short (under 300 ms), quiet (-6 to -10 dB under the core) | Wolverine claw scrape, Thor thunder crackle, GL construct hum, Spider web snap |
| Signature | fully unique | X/C/V moves, G ultimate, hero idle loop, spawn sting |

Sweetener placement rules:
- On the M1 finisher always; on M1-1 to M1-3 only if the sweetener is very short and soft (claws are a fair exception for Wolverine because the claws *are* the attack).
- On X/C/V hits always.
- Never on blocks (keep the outcome alphabet global, [04](04%20Outcome%20vocabulary%20hit%20whiff%20block%20parry.md)).

Asset budget estimate for 40 heroes: about 4 weight classes x ~20 core files = 80 shared files, plus ~3 sweeteners and ~8-12 signature files per hero = roughly 450-600 files total. Roblox's import quota is 2,000 audio per 30 days for ID-verified accounts ([59 Upload limits](59%20Audio%20upload%20formats%20limits%20and%20quotas.md)), so the quota is not the bottleneck; review time is.

## Failure checklist
- [ ] Sweetener louder than the core (identity drowns the outcome).
- [ ] Sweetener longer than the core tail (smears M1 cadence).
- [ ] Heroes in the same weight class with identical signature moves.
- [ ] A unique core per hero (huge asset count, no learnable alphabet).
- [ ] Sweetener on blocks.

## Sources
- [A Sound Effect: Mortal Kombat 1 audio](https://www.asoundeffect.com/mortal-kombat-1-game-audio/): read via fetch summary (shared core, character layers, sonic profiles).
- [MobileSyrup: Spider-Man 2 tech interview](https://mobilesyrup.com/2023/10/19/insomniac-games-marvels-spiderman-2-ps5-tech-interview): read via fetch summary (separate hero sets).
- [Roblox audio assets guide](https://create.roblox.com/docs/audio/assets): read (import quotas).

## Evidence limits
Asset counts are estimates. Sweetener levels are proposals.

## Next exercise
Pick three heroes from different classes and draft their sweetener plus signature list using [R2](R2%20Hero%20sound%20identity%20template.md); count files and check the total against the estimate.

Related: [Index](INDEX.md) · [R2 Hero sound identity template](R2%20Hero%20sound%20identity%20template.md) · [67 Superhero power archetypes](67%20Superhero%20power%20sound%20archetypes.md) · [09 Target material](09%20Target%20material%20response%20families.md)
