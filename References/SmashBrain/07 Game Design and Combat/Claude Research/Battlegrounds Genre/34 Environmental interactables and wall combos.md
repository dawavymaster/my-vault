---
title: "Environmental interactables and wall combos"
tags: [research, battlegrounds, genre, environment, throwables, wall-combo, finishers, deep-dive]
date: 2026-10-25
---
# Environmental interactables and wall combos

**Purpose.** Describe how the genre turns map props into combat tools and finishers, and how SMASH's maps could do the same. Read this when designing arena props or map-specific finishers.

## Mechanism, in my words
- **Throwables (JJS, TSB):** pick up a prop with M1 and throw it with M1. JJS: 15 unblockable bullet damage to the first person hit, ragdolls them, prop breaks; six prop types (trash cans, fire extinguishers that burst into mist, chairs with a higher arc, arcade machines that burst into coins, gravestones, pianos that play a bad chord). TSB: trash cans about every 30 tiles, about 20 % damage, unblockable, ragdolls; TSB has a badge for killing someone with a trash can (8.86 M awards).
- **Interactable finishers (HBG "IWOs"):** M1 a target next to an object and a special finisher plays: trash can, TV in the bar (turns off the lights), jukebox (plays a song drop), bench, burning pillar. HBG patches made them more common, gave them more ultimate charge, and required the target to be near the object.
- **Wall combos (TSB):** land the 4th M1 near a wall, then forward dash: 12 % and a character-specific animation; escapable with ragdoll cancel.
- **Character moves use props:** several JJS kits can throw or redirect throwables.
- **Props are also toys:** JJS arcade machines and pianos are playable, and billboards can display a custom image (kill-gated and moderated).

Why it matters: props make each map play differently, give free players a "big moment" without an ultimate, and create memorable kills.

## Application to Smash Universe
- SMASH maps (Metropolis Crossroads, Sunfall/Kahndaq) are detailed and destructible. **Proposal:** pick 3-4 iconic props per map as interactables: Metropolis taxis or newsstands, a Daily Planet globe statue; Kahndaq pots, market stalls, a fallen column. M1 next to one with a low-HP target plays a short, hero-agnostic finisher (push, no knockdown unless it is the KO).
- Throwables: a throw is a ranged attack anyone can use; keep its damage moderate and blockable to stay inside SMASH rules (no knockdown on non-G).
- Wall impacts: when a push-back finisher drives a target into a wall, add a wall-splat reaction (short, no extra stun) plus destruction. It sells force without breaking the G-only rule.
- All prop effects use non-mesh VFX for dust and sparks, physical props stay meshes.

## Failure checklist
- [ ] A throwable is unblockable and ragdolls (genre default, but violates SMASH rules).
- [ ] Interactable finishers trigger from too far away (HBG had to require proximity).
- [ ] Props respawn so slowly they are always gone, or so fast they are spammed.
- [ ] Custom image billboards bypass moderation (the vault has a texture moderation warning).

## Sources
- JJS Interactables (throwables, billboards, machines): https://jujutsu-shenanigans.fandom.com/wiki/Interactables
- TSB guide (trash can, wall combo): https://games.gg/roblox/guides/the-strongest-battlegrounds-combat-guide/ ; TSB badges (platform data): `https://badges.roblox.com/v1/universes/3808081382/badges`
- HBG Structures and Objects and update log (IWO changes in v1.8, v2.2): https://heroes-battlegrounds.fandom.com/wiki/Structures_and_Objects , https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- SMASH: [Destruction](../../SMASH%20Systems/Destruction.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

## Evidence limits
Prop rules are wiki claims; respawn timers are mostly unpublished.

## Next exercise
Walk Metropolis in Studio (read-only, in a later authorized session) and list ten props that are big, recognisable and near combat routes; pick four candidates for interactables and send the list to Track N (arena maps).

Related: [Track G index](INDEX.md) · [35 Destruction](35%20Destruction%20spectacle%20and%20its%20budget.md) · [45 Finishers](45%20Finishers%20and%20kill%20moments.md) · [N Arena maps](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)
