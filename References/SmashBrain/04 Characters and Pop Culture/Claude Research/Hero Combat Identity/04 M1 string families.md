---
title: M1 string families for a shared four-hit timing
tags: [research, combat, m1, animation, r6, hero-identity]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# M1 string families for a shared four-hit timing

**Purpose:** the M1 is the move a player sees most. Every hero has four hits with server contact seconds that should not change, a 0.3 s hitstun, a 4th-hit finisher and a 1.1 s pause after the string. This note defines **families** of M1 presentation so heroes differ without touching gameplay timing.

## Mechanism
- [Animations 323](../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md) shows the project already time-warps clips so the measured impact frame lands on the server's existing contact second. That is the slot for identity: anything before and after contact is free.
- Fighting games keep strings recognisable through **limb order and level**. Smash's Link jab is three sword hits (7, 5, 6 frame starts), Mario's is punch-punch-kick (2, 2, 3) ([UFD Link](https://ultimateframedata.com/link), [UFD Mario](https://ultimateframedata.com/mario)). The order (which limb, high or low, which side) is what the eye remembers.
- [Weight classes (track A)](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/33%20Character%20weight%20classes%20as%20timing%20multipliers.md) redistribute anticipation and settle inside fixed windows.

## Families (proposal)

Notation: R/L = right/left limb; "lvl" = height of contact (H head, M chest, L legs).

| Family | Hits 1-2-3-4 | Finisher reads as | Heroes in this track |
|---|---|---|---|
| **Boxer** | R jab H, L cross H, R hook M, L uppercut H | Rising pop | Mario, Shazam, Supergirl, Saitama (minimal version) |
| **Brawler heavy** | R hammer M, L hook M, R shoulder M, both-fist smash M | Ground-shaking stop | Doomsday, Bowser, Terminator |
| **Martial artist** | R palm M, L knee M, R spin-kick H, L heel drop H | Kick finisher | Garou, Sasuke, Kakashi, Scorpion, Sub-Zero |
| **Flowing palm** | Circular palm R, circular palm L, double palm, rising double palm | Smooth continuation | Garou (alt), Martian Manhunter |
| **Claw** | R rake, L rake, cross rake, two-hand lunge | Lunge | Venom |
| **Sword** | R diagonal down, R rising return, horizontal, thrust or overhead | Big arc | Ichigo, Link, Luke (one-hand saber), Sasuke (alt) |
| **Double blade** | Spin-cut front, back-end cut, double spin, overhead with both ends | 360 sweep | Darth Maul |
| **Chain/whip** | Short lash, return lash, overhead lash, wide circle | Wide circle | Ghost Rider, Scorpion (kunai alt) |
| **Gun-kata** | Pistol-whip, knee, elbow, point-blank shot (as a visual muzzle flash, damage still M1) | Muzzle flash | Red Hood |
| **Elastic** | Stretch jab, stretch jab other arm, whip kick, double-arm spring | Recoil snap | Luffy, Martian Manhunter (stretch alt) |
| **Mallet/blunt** | Upward swing, downward swing, spin, overhead slam | Slam | Harley Quinn |
| **Caster melee** | Palm strike with spark, backhand with spark, elbow, two-hand force push | Small energy pop | Doctor Strange, Raven, Doctor Doom, Magneto, Storm, Sinestro, Itachi |
| **Speedster** | Blur jab ×2 per hit, side-switch hits, spin kick | Afterimage reset | Reverse-Flash, Sonic, Shadow |
| **Tech/servo** | Arm-cannon butt, servo punch, knee, piston punch | Steam vent | Cyborg, Predator |

## R6 rules for families
- Change **which limb leads** and **contact height** between families; R6 can't change body shape, but it can change silhouette.
- Kick hits need weight over the support foot ([track A 13](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/13%20Weight%20shift%20over%20the%20support%20foot.md)).
- Weapon families hold the prop in the right hand; arcs come from shoulder plus torso yaw because R6 has no wrist ([track A 32](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/32%20Weapon%20and%20prop%20arcs%20without%20a%20wrist.md)).
- The finisher's last 4 frames must already be in a guard-compatible pose, because a 1.1 s pause follows and the next input must not pop.

## Failure checklist
- [ ] A family changes a contact second, damage or hitbox.
- [ ] Two families differ only in VFX colour.
- [ ] A caster's M1 shoots a projectile (that is an ability, not an M1).
- [ ] Gun-kata M1 hits at range instead of at melee distance.
- [ ] The finisher pose holds still for the full 1.1 s pause (looks frozen); it should settle into guard.

## Sources and what was read
- [UFD Link](https://ultimateframedata.com/link), [UFD Mario](https://ultimateframedata.com/mario), [UFD Sonic](https://ultimateframedata.com/sonic), [UFD Bowser](https://ultimateframedata.com/bowser): jab sequences and startups.
- Injustice wiki basic-attack tables (for example [Black Adam](https://injustice.fandom.com/wiki/Black_Adam)): named strings.
- Vault: [Animations 323](../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits and next exercise
Families are design proposals, not authored clips. **Exercise:** author the Boxer and Brawler-heavy families on the same contact seconds, record both at normal speed with VFX off, and ask whether a viewer can tell them apart.

Related: [Track index](INDEX.md) · [Combo strings (track A)](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/25%20Combo%20strings%20and%20repetition%20control.md) · [Jab chain ledger (track A)](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/L1%20Pose%20ledger%20-%20jab%20chain.md) · [06 Pose ledger notation](06%20R6%20pose%20ledger%20notation%20for%20packets.md)
