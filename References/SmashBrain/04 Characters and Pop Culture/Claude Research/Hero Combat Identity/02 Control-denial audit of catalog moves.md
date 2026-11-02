---
title: Control-denial audit of catalog moves (42 heroes)
tags: [research, combat, audit, rules, hero-identity]
date: 2026-10-25
status: document-audit
implementation: false
---

# Control-denial audit of catalog moves (42 heroes)

**Purpose:** the hero notes in `04 Characters and Pop Culture/SMASH Roster/` still describe many moves in their older form: freezes, binds and knockdowns on X, C, V and the special key. This audit lists every such line for the 42 heroes in this track and gives the conversion each packet proposes. It is a **document audit of the vault**, not a code audit. Live scripts may already be fixed.

## Method
I read the moves table of each hero note and flagged any text that says stun, frozen, freeze, root, bind, pinned, held for N s, knockdown, knocks down, trip, dazed or blinding on a non-G key. I then applied the conversion table in [00 Rules as constraints](00%20Current%20combat%20rules%20as%20kit%20constraints.md).

## Conflicts found

| Hero | Key | Catalog text (paraphrased) | Conflict | Packet proposal |
|---|---|---|---|---|
| Scorpion | X Spear | Hooks, hauls in, "stunned", uppercut | Stun on X | Pull with 0.35 s hold, uppercut is a launch |
| Sub-Zero | X Ice Ball | Frozen solid 1.3 s | Freeze on X | 40% slow for 1.5 s plus frost coating; 0.25 s flash-freeze hitch only if the owner rules it a grab freeze |
| Sub-Zero | C Ice Klone | Freezes the first enemy 1.2 s | Freeze on C | Statue shatters into a slow zone; no freeze |
| Sub-Zero | RMB Ice Slide | Trip, short knockdown | Knockdown on special key | Bump aside (knockback) |
| Raiden | V Shocker | Lift and four shocks, then throw | Hold likely over 0.35 s | Grab, 0.35 s hold, shocks continue as the victim is pushed away |
| Predator | C Wristblade Ambush | Knockdown | Knockdown on C | Pounce, stab, kick-off launch |
| Predator | V Net Launcher | Pinned to the floor 1.4 s | Long pin on V | Net wraps for 0.35 s, then 35% slow while it tightens |
| Terminator | C Servo Grip | Throat lift overhead, hurl | Hold length unstated | Lift within 0.35 s, the throw carries the rest |
| Black Adam | C Tyrant's Grip | Throat lift, three shocks, hurl | Hold length unstated | Same: 0.35 s lift, shocks on the throw arc |
| Sinestro | V Fear Cage | Roots the target, bars stab | Root length unstated | Cage holds 0.35 s, then becomes a damaging ring they can walk out of |
| Supergirl | C Freeze Breath | Third gust freezes solid 1 s | Freeze on C | Stacking slow, capped at 50% |
| Raven | C Umbral Grasp | Held 1.2 s | Long hold on C | 0.35 s squeeze, then the hand lifts them (launch) |
| Starfire | C Solar Dive | Knockdown within 8 studs | Knockdown on C | Blast pushes outward |
| Doomsday | C Extinction Stomp | Knocks everyone down | Knockdown on C | Quake pops targets up (small launch) and slows |
| Red Hood | C Concussion Charge | 0.7 s stun, blinding flash | Stun on C | Pushback plus a client-side white vignette, no control loss |
| Poison Ivy | C Strangling Vines | Bind 1.3 s | Long bind on C | 0.35 s snare, then a thorn patch that damages while they stay |
| Joker | V Crowbar Ambush | Short final knockdown | Knockdown on V | Final swing knocks back |
| Reverse-Flash | X Phasing Strike | Leaves them "dazed" | Ambiguous stun | Red sparks deal a short damage-over-time, no daze |
| Venom | V Feast | Grab and bite | Hold length unstated | 0.35 s grab, bite on release |
| Magneto | C Iron Maiden | Held 1.2 s | Long hold on C | Plates clamp 0.35 s, crush damage continues as they fall away |
| Storm | V Gale Force | Knocks down | Knockdown on V | Long knockback, no floor state |
| Storm | C Cyclone | Drags in for three hits, then tosses | Drag may imply hold | Drag allowed (movement, not stun); the toss is a launch |
| Cyclops | V Visor Sweep | Knockdown | Knockdown on V | Shove back |
| Doctor Doom | C Arcane Seal | Binds after following | Bind length unknown (catalog incomplete) | 0.35 s bind |
| Ghost Rider | V Hellcycle | Knockdown | Knockdown on V | Rider runs through; targets are bowled aside |
| Doctor Strange | C Crimson Bands | Roots in place | Root length unstated | 0.35 s root, then bands drag them a short way |
| Sasuke | X Chidori Sharp Spear | Short stun | Stun on X | Pierce with a brief 25% slow |
| Itachi | V Genjutsu Gaze | Freezes in an illusion | Freeze on V | Look-to-lose: their camera drifts and colour inverts, 30% slow, no freeze; full freeze only on a future G |
| Monkey D. Luffy | C Gatling | "Holds and pummels" | Hold length unstated | Multi-hit pushes them slowly back; no hold |
| Garou | V Hunter's Grasp | Face grab, lift, slam to ground | Slam implies knockdown | Slam bounces them up and away (launch) |
| Mario | V Cape Spin | Melee attackers "dazed" | Daze on V | Turn-around only (they face the wrong way for 0.3 s visually, inputs kept) |
| Bowser | C Flying Slam | Leap with victim, body slam | Long hold plus slam | Short grab, the slam is a launch; or move the full slam to G |
| Darth Maul | C Force Choke | Lift and choke, fling | Hold length unstated | 0.35 s choke-lift, then fling (knockback) |
| Kakashi | RMB Sharingan Copy | Copies X/C/V/G | Copying a G could carry a stun onto Kakashi's key | Copied G keeps its stun only when cast from Kakashi's G key |

## Heroes with no conflict found in text
Shazam, Cyborg, Martian Manhunter, Harley Quinn, Vegeta, Ichigo, Madara, Saitama, Link, Sonic, Luke Skywalker, Shadow. Several of these already use the words "launch" or "blasts away", which fit the rules. G moves were not flagged because G may stun and knock down.

## Why this matters for identity
The fighting-game versions of Sub-Zero, Itachi and Predator get their identity from control. Removing that control without a replacement makes them generic projectile users. Each packet therefore gives the hero a different **non-control** signature: Sub-Zero's slow zones and statues, Itachi's look-away rule, Predator's mark-and-cloak.

## Failure checklist
- [ ] This audit is treated as proof that the live game has these bugs (it only audits documents).
- [ ] A packet proposal reintroduces a conflict listed here.
- [ ] "Drag" is misread as a stun (drag is allowed; lost inputs beyond 0.35 s are not).

## Sources and what was read
- Vault: the moves tables of 42 notes in [Heroes](../../SMASH%20Roster/INDEX.md), read in full; [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) combat lines.

## Evidence limits and next exercise
Document audit only; no scripts were opened (files-only track). **Exercise:** in a later approved code session, grep each flagged ability's server module for stun, knockdown and hold durations, and update this table with what the code actually does.

Related: [Track index](INDEX.md) · [00 Rules as constraints](00%20Current%20combat%20rules%20as%20kit%20constraints.md) · [92 Source ledger and gaps](92%20Source%20ledger%20and%20gaps.md)
