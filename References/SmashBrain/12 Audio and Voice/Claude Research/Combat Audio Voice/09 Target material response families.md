---
title: Target material response families
tags: [research, audio, impact, material, armor]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Target material response families

**Purpose:** decide when the *victim* should change the hit sound (armour, shield, robot body, energy barrier) and keep that within a small, learnable set.

## Mechanism
Mortal Kombat 1 separates impact categories by what is hit: face hits (more squish), body blows (more crunch), magic, bladed and blunt weapons. Each still reads as "a successful hit", but the texture tells you what kind. Insomniac gave each enemy faction its own weapon sound version so players could tell who was shooting. God of War Ragnarok gave the spear separate impacts for stabs, blunt-side and slices.

The general model is **attacker sound x target material**: the attacker supplies the whoosh and the transient energy; the target supplies the body texture. A middleware "switch" chooses the target layer by a material tag on the victim.

## Application to Smash Universe
SMASH has R6 heroes with very different bodies: armoured (Iron Man, Cyborg, Batman's armour skins, Sentry), organic (Spider-Man, Naruto), monstrous (Hulk, Venom, Battle Beast), energy-shielded (Green Lantern constructs). A full material matrix would explode the asset count, so keep **four target families**:

| Target family | Body layer | Heroes (proposal) |
|---|---|---|
| Flesh/cloth (default) | leather, meat, cloth snap | most heroes |
| Metal/armour | dull metal knock, short ring | Iron Man, Cyborg, armoured skins |
| Heavy/monster | thick low thud, no ring | Hulk, Battle Beast, Venom, Thragg |
| Energy barrier | crackle, glassy zap, no meat | GL construct shield, force fields |

Rules:
- The attacker's tier decides loudness and tail; the target family only swaps the body texture.
- Tag victims with a character attribute (e.g. `AudioMaterial = "Metal"`), read client-side.
- Skins may override material only when the skin truly changes the body (an armoured skin), recorded in the hero note.
- Shields used for blocking (Captain America) use the metal family *for blocks only*.

## Failure checklist
- [ ] Material layer louder than the attacker's transient (victim dominates).
- [ ] More than four families (players can't learn them; asset count explodes).
- [ ] Material chosen by skin colour or theme rather than actual body.
- [ ] Energy barrier hits that still contain meat layers.
- [ ] Missing default when the attribute is absent.

## Sources
- [A Sound Effect: Mortal Kombat 1 audio](https://www.asoundeffect.com/mortal-kombat-1-game-audio/): read via fetch summary.
- [A Sound Effect: Marvel's Spider-Man sound](https://www.asoundeffect.com/marvels-spider-man-sound/): read via fetch summary (faction-specific weapon versions).
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary (spear stab/blunt/slice impacts).
- Vault: [Material response sound families](../../Development%20Studies/Audio/Material%20response%20sound%20families.md).

## Evidence limits
Hero-to-family assignment is a proposal. No asset count or runtime cost has been measured.

## Next exercise
List the roster against the four families; count how many need a non-default family. If more than a third do, reconsider whether the default is right.

Related: [Index](INDEX.md) · [02 Impact anatomy](02%20Impact%20anatomy%20transient%20body%20tail.md) · [10 Shared core plus hero sweeteners](10%20Shared%20core%20plus%20hero%20sweeteners.md) · [04 Outcome vocabulary](04%20Outcome%20vocabulary%20hit%20whiff%20block%20parry.md)
