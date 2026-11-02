---
title: "Matrix: M1 chain specifications"
tags: [research, battlegrounds, genre, matrix, m1, combat-numbers]
date: 2026-10-25
---
# Matrix: M1 chain specifications

**Purpose.** Put every published M1 number side by side so SMASH tuning starts from known values. Read this before touching PunchDamage, PunchCooldown, hitstun or the post-combo pause.

## Matrix
| Property | JJS (wiki) | TSB (wiki / guide) | HBG (wiki/log) | Deepwoken (wiki) | UBG (wiki) | SMASH now |
|---|---|---|---|---|---|---|
| Hits per chain | 4 | 4 | 4 (combos written as "3 M1 + downslam") | 3 swings + flourish kick | M1 light, M2 heavy, no fixed chain | 4 |
| Damage | 3+3+4+4 = 14 of ~100 HP | 14 % per chain (wiki); 3/3/4/5 % (guide) | not listed | weapon-based | light 10-12 % per hit (wiki claim) | PunchDamage 12 per hit |
| Startup | 0.16-0.23 s, usually 0.20-0.23 | not published | "frontdash combo starter now slower" (v1.3) | uppercut windup fixed at 0.9 speed | not published | not recorded |
| Active time | about 16 ms, 8x8x8 stud box | not published | "M1 hitbox size increase" (v1.3), "hitbox size reduced" (v3.6) | weapon-based | not published | not recorded |
| Stun on hit | about 0.75 s | not published | "every punch's stun is now longer" (v1.3) | short stun that cancels the victim's attack and casting | slows (Kimura style) | 0.3 s hitstun |
| Blocked M1 | double endlag for the attacker | guide: blocked from the front only | not listed | posture damage instead of health | reduces damage; guard can break | 0.4x damage to blocker |
| Pull toward target | about 1 stud | not published | not listed | not listed | not listed | not recorded |
| Chain downtime | 2 s | 2 s cooldown (wiki) | not listed | small endlag after flourish | none | 1.1 s post-combo pause |
| Fourth hit | ragdoll + destruction; neutral, uppercut or downslam variant | knockback (4th hit "knocks players back") | ragdoll; downslam unblockable | flourish launches away "to prevent infinites" | n/a | push-back finisher, no knockdown (G-only rule) |
| Hit while attacking | interrupts | interrupts | interrupts | your swing is cancelled | n/a | interrupts |

## What stands out
- **Four hits, then a reset, is the genre norm.** Deepwoken's three-plus-flourish also ends the string with a push so it cannot loop.
- **JJS's stun (about 0.75 s) is more than double SMASH's 0.3 s.** JJS stun is long enough to link a move after the M1s. SMASH's shorter stun was an owner decision to stop endless locks, and is fine, but it means "M1, M1, M1, ability" links will be harder in SMASH unless abilities have fast startup.
- **The downtime after a full chain (2 s in JJS and TSB) is longer than SMASH's 1.1 s.** SMASH strings come back faster, which favours the attacker in M1 trades.
- **Blocking an M1 costs the attacker** (double endlag in JJS, posture in Deepwoken). In SMASH a blocked M1 only reduces damage. That makes blocking a damage sponge rather than a punish opportunity.

## Application to Smash Universe
- Keep the 4-hit chain and the 0.3 s hitstun (owner-approved).
- **Proposal to test:** add extra attacker endlag when an M1 is blocked (start at +0.15 s), so the defender gets a real reward for blocking instead of just less damage. See [15](15%20Block%20-%20frontal%20guard%20and%20its%20costs.md).
- Record the missing SMASH numbers (startup, active window, hitbox size, pull distance) in [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md) from the live config before any change, so a future tuning pass has a baseline.

## Failure checklist
- [ ] SMASH numbers are changed toward a competitor without recording the old value.
- [ ] Stun is raised toward 0.75 s, re-creating the endless lock the owner removed.
- [ ] Blocked M1s have no cost for the attacker.
- [ ] The fourth hit knocks down (violates the G-only rule).

## Sources
- JJS combat tab (community wiki): https://jujutsu-shenanigans.fandom.com/wiki/Template:CombatTabs
- TSB fan wiki: https://the-strongest-battlegrounds.fandom.com/wiki/The_Strongest_Hero ; games.gg guide: https://games.gg/roblox/guides/the-strongest-battlegrounds-combat-guide/
- HBG Update Log, 2023 (official log via wiki): https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- Deepwoken Combat page: https://deepwoken.fandom.com/wiki/Posture
- UBG M1 page: https://untitledboxinggame.fandom.com/wiki/M1
- SMASH: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (2026-10-17 gameplay decisions, 2026-10-25 1.1 s pause), [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md)

## Evidence limits
All competitor values are wiki or guide claims. The two TSB sources disagree on damage. No footage was measured.

## Next exercise
Capture TSB and JJS M1 strings at 60 fps on a dummy, count frames from click to first contact and from fourth hit to the next possible first hit, and add a "measured" row.

Related: [Track G index](INDEX.md) · [12 M1 chain anatomy](12%20M1%20four-hit%20chain%20anatomy.md) · [65 Tuning sheet](65%20Proposed%20tuning%20sheet%20to%20test.md) · [A 28 leads](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/28%20Battlegrounds-genre%20conventions%20as%20leads.md)
