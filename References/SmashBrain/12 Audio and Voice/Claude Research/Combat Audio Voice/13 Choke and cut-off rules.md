---
title: Choke and cut-off rules
tags: [research, audio, voice-management, tails, lifecycle]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Choke and cut-off rules

**Purpose:** define which sounds stop other sounds, so tails, loops and old events never pile up into noise.

## Mechanism
In a drum machine a "choke group" makes an open hi-hat stop when the closed one plays. Game audio uses the same idea. God of War Ragnarok's spear impacts cut off the spear's own finisher tails and ring-outs when they connect, so a new event replaces an old tail rather than stacking on it. God of War (2018) built many sounds from modular Start/Loop/Release pieces so a move that is interrupted plays a proper release instead of being cut mid-loop or left running.

Choke rules answer three questions:
1. **Self-choke:** does a new instance of the same sound stop the old one? (Yes for tails and loops; no for transients.)
2. **Family choke:** does a new event from the same hero stop that hero's older tails? (Usually yes.)
3. **Priority choke:** when the mix is full, which sound gives way? (See [32 Voice limits](32%20Voice%20limits%20priority%20and%20stealing.md).)

A choke should fade out over 30-80 ms, never cut instantly (instant cuts click).

## Application to Smash Universe
| Sound | Self-choke | Choked by | Fade |
|---|---|---|---|
| M1 impact tail | yes, per attacker | the next M1 impact from the same attacker | 40 ms |
| Finisher tail | yes | the attacker's next ability start, or victim's KO sting | 80 ms |
| Charge loop | yes | release, cancel, stun, death, respawn | play release or 60 ms fade |
| Beam/aura loop | yes | ability end, death, respawn, cutscene start | 80 ms |
| Voice line | per speaker, yes | the same speaker's higher-priority line | 120 ms |
| Ambience | never by combat | map change only | crossfade 2 s |
| Music | never by combat | music state change | musical transition |

Lifecycle hooks that must stop a hero's loops: ability end, ability cancel, the hero's death, respawn/character replacement, ultimate cutscene start, round end, player leaving. The existing competency challenge in the vault (beam hum survives respawn) is exactly this failure.

## Failure checklist
- [ ] A loop survives death, respawn or a cutscene.
- [ ] Tails stack across a 4-hit string.
- [ ] Instant cut causes a click.
- [ ] A choke stops another player's sound (chokes are per attacker/speaker).
- [ ] Interrupted ability stops with no release sound (feels broken).

## Sources
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary (impacts cut finisher tails).
- [A Sound Effect: God of War (2018)](https://asoundeffect.com/god-of-war-sound/): read via fetch summary (Start/Loop/Release modules).
- Vault: [Loop lifecycle and cancellation](../../Development%20Studies/Audio/Loop%20lifecycle%20and%20cancellation.md), [Cancellation matrix for temporary features](../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Cancellation%20matrix%20for%20temporary%20features.md).

## Evidence limits
Fade times are proposals. Choke behaviour must be implemented in SMASH scripts; Roblox has no built-in choke groups.

## Next exercise
Write a cancellation matrix for one hero's charge ability: start, release, cancel by stun (G only), death, respawn, cutscene, leave. For each, write which sound plays and which stops.

Related: [Index](INDEX.md) · [15 Charge-up loops](15%20Charge-up%20loops%20and%20releases.md) · [22 Status and buff loops](22%20Status%20and%20buff%20loops.md) · [32 Voice limits](32%20Voice%20limits%20priority%20and%20stealing.md)
