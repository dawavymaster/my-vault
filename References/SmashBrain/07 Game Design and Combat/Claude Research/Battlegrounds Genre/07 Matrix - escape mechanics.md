---
title: "Matrix: escape mechanics (ragdoll cancel, burst, vent, instinct)"
tags: [research, battlegrounds, genre, matrix, escape, evasive, burst]
date: 2026-10-25
---
# Matrix: escape mechanics

**Purpose.** Compare every "get out of a combo" system, because escapes decide how long combos can be and how fair the genre feels. Read this before adding or rejecting any escape mechanic in SMASH.

## Matrix
| Game | Name | How it charges | What it does | Limits |
|---|---|---|---|---|
| JJS | Ragdoll cancel / evasive | Bar fills from damage: above 50 HP full after ~77 taken or 200 dealt; at or below 50 HP after 62.5 taken or 100 dealt; +20 % when downslammed in ragdoll or hit on wake-up; full on a kill; soda refills slowly | Side dash while ragdolled: quick-step, stand up, ~1 s of i-frames, gust of wind | Some moves disable it ("No Evasive" tag) |
| JJS | Anti-team burst | Triggered when 2+ enemies hit you inside 1.75 s (white outline, torso orb) | Side dash: heal 10 HP, full evasive bar, chainable if hit again in 1.75 s | Weaker one-off version when a third party interrupts your action |
| JJS | Directional influence | Always on | Hold a direction while launched to drift ~5 studs | Small |
| JJS | Wake-up immunity | After any ragdoll | ~0.5 s of melee-stun immunity | Doesn't cancel carried-over M1 stun |
| TSB | Ragdoll cancel | Time-based, once per 30 s (guide claim) | Side or back dash breaks ragdoll | Wall combos can be escaped with it |
| HBG | Recovery dash / evasive | Not documented | Q while ragdolled | Ragdoll get-up gives 0.6 s invulnerability, shown with a white highlight (v1.1) |
| Deepwoken | Vent | Needs 40+ tempo; tempo gained by hitting or being hit, decays over time | Pushes nearby enemies away, 5 damage, clears knockdown | Can be parried, blocked or rolled; a failed vent stuns you |
| Blox Fruits | Instinct (Ken) | Toggle; 2+ dodge charges by level; each charge ~50 s | Dodges incoming hits automatically | Some moves break it; holding a move turns it off |
| Blox Fruits | Flash Step | Ability | Teleport escape | Hitbox delay can pull you back on high ping |

## Patterns
- **Every serious game has a once-in-a-while escape.** The cost structure differs: time (TSB), damage taken and dealt (JJS), tempo (Deepwoken), charges (Blox Fruits).
- **JJS ties the escape to both giving and taking damage,** and speeds it up when you're losing. That is a comeback mechanic: the weaker player gets more escapes.
- **Escapes have a visible tell** (gust of wind, white highlight, outline and orb). Both players can see the state.
- **Attackers get tools to bait escapes** (moves that disable evasive, feints). That turns the escape into a mind game rather than a panic button.

## Application to Smash Universe
SMASH has almost no knockdown (only G), so the genre's main reason for an escape (ragdoll loops) is mostly absent. The 1.1 s post-combo pause and the "no endless lock when attackers alternate" rule already cap single-attacker pressure. The real SMASH gap is **being ganged up on in FFA**: three players alternating M1 strings can still lock someone.
- **Proposal (highest value):** a JJS-style anti-team burst. If 2+ different attackers hit you within 1.75 s, Q becomes a burst for one use: a short push-away and a few HP. It denies nobody control and only fires in a gank. See [22](22%20Anti-team%20burst%20and%20third-party%20rules.md).
- Do not add a general ragdoll cancel unless G knockdowns become long enough to need one; test the current G ultimates first.
- Whatever escape exists must have a visible tell for every client.

## Failure checklist
- [ ] An escape can be used every few seconds (removes combo play entirely).
- [ ] An escape has no tell, so attackers can't read it.
- [ ] The escape pushes enemies with knockback that knocks down (violates G-only).
- [ ] The escape rewards the person ganging up instead of the victim.

## Sources
- JJS Mechanics tab (ragdoll, evasive, DI, burst, anti-run): https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- JJS Tips & Techs (baiting the evasive): https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs
- TSB guide (30 s ragdoll cancel): https://games.gg/roblox/guides/the-strongest-battlegrounds-combat-guide/
- HBG update log v1.1 (0.6 s get-up invulnerability): https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- Deepwoken Combat page (vent, tempo): https://deepwoken.fandom.com/wiki/Posture
- Blox Fruits PvP and Instinct: https://blox-fruits.fandom.com/wiki/PvP , https://blox-fruits.fandom.com/wiki/Instinct
- Glossary entries "Burst" and "Combo Breaker": https://glossary.infil.net/

## Evidence limits
The TSB 30-second figure is from one guide and may be outdated; HBG's evasive charge rule isn't documented on its wiki.

## Next exercise
Log a 10-minute SMASH FFA test with bots: count how often a player is hit by 2+ attackers within 1.75 s, and how much damage those windows dealt. If it is rare, the burst proposal is low priority.

Related: [Track G index](INDEX.md) · [21 Escape economy](21%20The%20escape%20resource%20economy.md) · [22 Anti-team burst](22%20Anti-team%20burst%20and%20third-party%20rules.md) · [20 Ragdoll state machine](20%20Ragdoll%20and%20knockdown%20state%20machine.md)
