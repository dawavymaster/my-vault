---
title: "Feints and cancels"
tags: [research, battlegrounds, genre, feint, cancel, mind-games, deep-dive]
date: 2026-10-25
---
# Feints and cancels

**Purpose.** Explain how the genre lets attackers fake a move to beat timed defenses, and what SMASH needs since its parry is generous. Read this before adding any cancel or fake-out.

## Mechanism, in my words
A feint starts an attack's windup and then stops it before the hit, to bait a block, parry, dodge or counter.
- **JJS (per character):** Vessel's special, Combat Instincts, cancels an M1 or a skill's windup with no endlag and keeps the move off cooldown; 2 s cooldown. Switcher's feints were patched several times ("feinting moves cuts the move cooldown instead of resetting"; "feinting before hitboxes come out will put them on half their cooldown"). Some feints are used for mobility (feinting an air move to keep the jump height).
- **Deepwoken (universal):** M2 during a swing's windup feints it; you can feint a swing into a spell; feints have a cooldown icon and slight endlag. The wiki stresses feints only work without a rhythm, and that a known pattern turns them into a weakness.
- **UBG:** M2 + M1 feints a heavy punch.
- **Glossary:** the cancel, kara cancel and option select entries describe the same family of tricks in classic fighters.

Why games want feints: timed defenses (parry, counters) become guessing games instead of reaction tests. Without feints, a good parrier wins every exchange.

## Application to Smash Universe
SMASH's parry triggers off a block press with a 0.18 s window and a 0.35 s stun on the attacker, and a miss still blocks ([16](16%20Perfect%20block%20parry%20and%20counter%20compared.md)). That is very safe for the defender, so attackers need a way to bait it.
- **Proposal to test:** a universal M1 feint: right-click during the first 0.12 s of an M1 cancels it, with a 1.5 s feint cooldown shown as a small icon. It doesn't touch the no-RMB-abilities rule because it is a cancel of the basic attack, not an ability, but **confirm with the owner** since RMB was explicitly freed up.
- Alternative without RMB: let pressing Q during an ability's first 0.1 s cancel it (the dash-cancel in [19](19%20Side%20and%20back%20dash%20as%20the%20evasive%20verb.md)) and leave a half cooldown. That doubles as a feint.
- Bots should occasionally feint so players learn the idea ([Arena AI](../../SMASH%20Systems/Arena%20AI.md)).

## Failure checklist
- [ ] Feints are free (no cooldown), making defense hopeless.
- [ ] A feint and a real swing look different early, so nobody is fooled.
- [ ] Feinting a big ability refunds its full cooldown.
- [ ] The feint uses RMB without owner approval.

## Sources
- JJS Vessel (Combat Instincts): https://jujutsu-shenanigans.fandom.com/wiki/Vessel
- JJS update log V1.81 (Switcher feint changes): https://jujutsu-shenanigans.fandom.com/wiki/Update_Log/V1.90_to_V1.81
- JJS Tips & Techs (feinting to bait ragdoll cancel): https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs
- Deepwoken Combat page (Feinting): https://deepwoken.fandom.com/wiki/Posture
- UBG controls (feint M2 + M1): https://www.roblox.com/games/13621938427
- Glossary: Cancel, Kara Cancel, Option Select, Conditioning, Bait: https://glossary.infil.net/
- SMASH: [Q dash](../../SMASH%20Systems/Q%20dash.md) (no RMB abilities)

## Evidence limits
Mechanics from wikis; no measurement of how often feints are used.

## Next exercise
Run a parry-heavy test: one player only parries, another attacks with and without the proposed feint. Count parries landed per minute in each case.

Related: [Track G index](INDEX.md) · [16 Parry](16%20Perfect%20block%20parry%20and%20counter%20compared.md) · [25 Endlag](25%20Endlag%20and%20whiff%20punishment.md) · [56 Deepwoken](56%20Deepwoken%20posture%20parry%20feint%20-%20what%20transfers.md)
