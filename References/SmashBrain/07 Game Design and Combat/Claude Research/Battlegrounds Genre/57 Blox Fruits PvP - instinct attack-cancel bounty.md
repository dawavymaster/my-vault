---
title: "Blox Fruits PvP: instinct, attack-cancel and bounty"
tags: [research, battlegrounds, genre, blox-fruits, pvp, contrast, netcode]
date: 2026-10-25
---
# Blox Fruits PvP: instinct, attack-cancel and bounty

**Purpose.** Learn from the largest Roblox action game's PvP rules, especially the ones its own wiki calls unfair, before SMASH copies anything similar. Read this when designing stakes, interrupts or toggled defenses.

## Mechanisms, in my words
- **Held-skill interruption:** if you are damaged while holding a charge skill, the skill fires early (with exceptions). Mobility skills like flight stop when you are hit.
- **Attack-cancel system:** if you start an attack and are damaged at the same moment, the animation plays but the skill doesn't. The wiki itself says this "can glitch" with ping and favours players with low ping and fast connections, and that fixes only helped "to a certain degree".
- **Hitbox delay:** when teleporting or dashing during an animation, your hitbox lags behind your visible character for a moment on high ping, so a fast hard stun can pull you back to where you were.
- **Instinct (Ken):** a toggled state that auto-dodges incoming hits using charges (2 at level 1, more with levels; each recharges in about 50 s). Some moves "break" it; holding a move while hit turns it off; the "Instinct trick" is turning it on between an opponent's moves to dodge non-breaking moves.
- **Stun classes:** soft (one action limited, under about 1 s), medium (several, about 1-2 s), hard (everything, often 2 s+). Combos chain stuns from several items.
- **Stakes:** bounty/honor gains and losses, a level-gap rule (no reward beyond 25 %), 15-minute PvP immunity after death in the first sea, combat-log penalties ("left the game and has been penalized!").

## What SMASH should take and avoid
- **Avoid "simultaneous hit cancels both attacks" rules** decided on the server without lag compensation; the Blox Fruits wiki documents exactly how that feels unfair. Hand the design to Track K.
- **Avoid toggled auto-dodge** (Instinct): it removes the defender's timing skill and adds a hidden resource.
- **Take the honest stun classes** as vocabulary: SMASH's control rules are all "soft" except G, and labelling them that way helps balance talk.
- **Take combat-log penalties** only if a mode has stakes (ranked).
- **Take the level-gap reward rule idea** for anti-farming: no Credits for KOs on players far below your level, if SMASH adds levels.
- Held-charge interruption (green hold-to-aim cards): decide whether a hit fires the charge early, cancels it, or is ignored, and show it.

## Failure checklist
- [ ] A rule silently favours low-ping players.
- [ ] Hidden auto-dodges make hits feel random.
- [ ] Hold-to-aim abilities behave differently when interrupted than the card suggests.
- [ ] Players can farm rewards from much weaker players.

## Sources
- Blox Fruits PvP mechanics: https://blox-fruits.fandom.com/wiki/PvP
- Blox Fruits Instinct, Stun, Combos, Bounty/Honor System: https://blox-fruits.fandom.com/wiki/Instinct , https://blox-fruits.fandom.com/wiki/Stun , https://blox-fruits.fandom.com/wiki/Combos , https://blox-fruits.fandom.com/wiki/Bounty_and_Honor_System
- Blox Fruits description (platform data): https://www.roblox.com/games/2753915549
- SMASH: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (hold-to-aim card colour)

## Evidence limits
Wiki descriptions; the netcode claims are the wiki writers' explanation, not the developer's.

## Next exercise
Decide and document the interruption rule for SMASH's green hold-to-aim abilities (fire early, cancel or ignore), with one example hero, and send it to Track K for the authority model.

Related: [Track G index](INDEX.md) · [60 Ping fairness](60%20Ping%20hitboxes%20and%20fairness%20complaints.md) · [07 Escape matrix](07%20Matrix%20-%20escape%20mechanics.md) · [K Combat systems engineering](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)
