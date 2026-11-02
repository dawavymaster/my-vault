---
title: "Combo length control"
tags: [research, battlegrounds, genre, combos, damage-scaling, balance, deep-dive]
date: 2026-10-25
---
# Combo length control

**Purpose.** Collect every tool the genre uses to stop combos from becoming one-shots, so SMASH can choose its own deliberately. Read this when any combo exceeds about half a health bar.

## The tools, in my words
| Tool | How it limits combos | Genre example |
|---|---|---|
| **Chain downtime** | M1s can't restart for a while | 2 s in JJS and TSB |
| **Finisher push** | The last hit pushes the target out of range | 4th M1 knockback (all), Deepwoken flourish "to prevent infinite combos" |
| **Escape resource** | The victim can break out once | JJS evasive, TSB ragdoll cancel |
| **Ragdoll rules** | Some moves can't hit downed targets | JJS "cannot bypass ragdoll"; TSB downslam can't hit the same target twice in one ragdoll |
| **Wake-up immunity** | Short protection after standing | JJS 0.5 s, HBG 0.6 s |
| **Cooldowns** | Abilities are spent | 14-20 s on JJS and TSB moves |
| **Damage scaling** | Later hits do less | Glossary standard; not documented in Roblox wikis read |
| **Gravity scaling** | Juggled targets fall faster | Glossary standard; JJS raised aerial combo reset time (V1.83) |
| **Patches** | Developers remove loops players find | JJS lists "getup theory" infinite as outdated; HBG nerfed moves after one-shot combos |

## Evidence that combos are long anyway
Community combo pages advertise very high damage. HBG combo entries claim 66 %, 73.5 %, 87.7 %, 91.5 % and "96-98 %" for one chain, and some marked "ONE SHOT". HBG's tier list ranks characters by the damage of all their moves. The genre tolerates near-lethal combos because each fight is short and you respawn instantly; the escape resource is what keeps it from being hopeless.

## Application to Smash Universe
SMASH's owner rules already cap combos hard: 0.3 s hitstun, no M1 knockdown, the 1.1 s post-combo pause, "no endless lock when attackers alternate", 0.35 s grab caps.
- SMASH's risk is the opposite of the genre's: **combos may be too short to feel expressive.** A "combo" might be only M1 x4 then an ability that the defender can block in between.
- **Proposal:** define a target "bread-and-butter" combo for each hero (e.g. 4 M1 → X → M1 x2) that is guaranteed only if X has fast startup (under 0.25 s) and lands within the 0.3 s stun window. Document it on each hero's note and in the tutorial.
- Add simple damage scaling for any hit after the 6th in a string (e.g. -10 % per hit, floor 50 %) so no combination of abilities becomes a one-shot.
- G ultimates are the only intended near-lethal combo; keep it that way.

## Failure checklist
- [ ] A non-G sequence kills from full health.
- [ ] No hero has a guaranteed combo at all (nothing to learn).
- [ ] Two players alternating M1s can lock a third (owner rule).
- [ ] Damage scaling makes long combos pointless (floor too low).

## Sources
- JJS combat and mechanics tabs: https://jujutsu-shenanigans.fandom.com/wiki/Template:CombatTabs , https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- JJS Tips & Techs (getup theory outdated): https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs
- TSB guide (downslam rule): https://games.gg/roblox/guides/the-strongest-battlegrounds-combat-guide/
- HBG Combos and Tier List (community combo damage claims): https://heroes-battlegrounds.fandom.com/wiki/Combos , https://heroes-battlegrounds.fandom.com/wiki/Tier_List
- Deepwoken Combat page (flourish prevents infinites): https://deepwoken.fandom.com/wiki/Posture
- Glossary: Damage Scaling, Gravity Scaling, Infinite, Touch of Death: https://glossary.infil.net/
- SMASH: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

## Evidence limits
HBG combo damage is self-reported by wiki editors and may predate nerfs.

## Next exercise
For the three Common heroes, find the highest-damage guaranteed sequence at 100 ms ping in a test place and record it; if any exceeds 50 % HP without G, flag it.

Related: [Track G index](INDEX.md) · [12 M1 anatomy](12%20M1%20four-hit%20chain%20anatomy.md) · [21 Escape economy](21%20The%20escape%20resource%20economy.md) · [65 Tuning sheet](65%20Proposed%20tuning%20sheet%20to%20test.md)
