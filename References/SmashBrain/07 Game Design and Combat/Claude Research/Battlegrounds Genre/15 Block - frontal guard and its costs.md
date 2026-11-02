---
title: "Block: frontal guard and its costs"
tags: [research, battlegrounds, genre, block, defense, deep-dive]
date: 2026-10-25
---
# Block: frontal guard and its costs

**Purpose.** Describe how the genre makes holding block useful but never free, and how SMASH's F block could follow. Read this before changing block damage, block angle or block movement.

## Mechanism, in my words
Holding block in TSB/JJS works like a shield with rules:
- **Direction:** it only covers the front (JJS: an angle under 180°; TSB: hits from behind always connect). Some attacks are marked "360° blockable" and can be blocked from any side.
- **Cost while holding:** JJS slows you and stops you from attacking or dashing. You trade mobility for safety.
- **Effect:** it cancels damage and stun from most attacks. Some moves only lose part of their damage, some are unblockable, some need a perfect block and some get stronger when blocked.
- **Punish:** an attacker whose M1 is blocked has double recovery in JJS, so the defender can hit back.
- **Breakers:** grabs and unblockables, side-dash M1s and front-dash "wrap arounds" (a 180° camera flick after dashing past the blocker) are the attacker's tools. Deepwoken stores repeated blocking in a posture bar that breaks into a 1.05 s stun. UBG says guards break and some styles have weak guards.

The result is a triangle: attacking beats waiting, blocking beats attacking (and earns a punish), and grabs/repositioning beat blocking.

## Application to Smash Universe
Current SMASH block: F, melee damage x0.4, parry on timing (0.18 s window). Block cost and direction aren't recorded in the vault.
**Proposals to test (in order of value):**
1. **Attacker punish on blocked M1** (+0.15 s recovery) so blocking earns a turn.
2. **Front-only block** (180°) so flanking and Q-dash positioning matter; abilities can declare "360° blockable".
3. **Move slowly while blocking** (60 % walk) and no sprint.
4. **Block-break on repeated blocking** within a short window, capped at a 0.35 s guard-break stagger. This denies control and **needs owner approval** under the G-only rule (precedent: parry stun 0.35 s, grabs 0.35 s).
5. Tag each X/C/V ability as blockable, partly blockable, unblockable or 360° blockable on its card.

## Failure checklist
- [ ] Block reduces damage but the attacker loses nothing, so M1 spam is safe.
- [ ] Blocking hits from behind looks wrong at the combat camera.
- [ ] An unblockable move has no visible tell.
- [ ] Guard break stagger exceeds 0.35 s or works like a knockdown.
- [ ] Bots block perfectly from all sides.

## Sources
- JJS combat tab (Block): https://jujutsu-shenanigans.fandom.com/wiki/Template:CombatTabs
- JJS Tips & Techs (wrap around, side-dashing M1): https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs
- TSB guide (front only; behind always connects): https://games.gg/roblox/guides/the-strongest-battlegrounds-combat-guide/
- Deepwoken Combat page (posture, guard break 1.05 s, shaky block): https://deepwoken.fandom.com/wiki/Posture
- UBG Block: https://untitledboxinggame.fandom.com/wiki/Block
- Glossary: Guard Crush, Pushback: https://glossary.infil.net/
- SMASH: [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md)

## Evidence limits
Block angles and slowdowns are wiki descriptions without numbers except Deepwoken's 1.05 s.

## Next exercise
Read SMASH's current block code path (read-only) and record: block angle, movement speed while blocking, whether the attacker gets extra recovery on a blocked hit. Add those three values to [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md).

Related: [Track G index](INDEX.md) · [05 Defense matrix](05%20Matrix%20-%20defense%20options.md) · [16 Perfect block vs parry](16%20Perfect%20block%20parry%20and%20counter%20compared.md) · [56 Deepwoken posture](56%20Deepwoken%20posture%20parry%20feint%20-%20what%20transfers.md)
