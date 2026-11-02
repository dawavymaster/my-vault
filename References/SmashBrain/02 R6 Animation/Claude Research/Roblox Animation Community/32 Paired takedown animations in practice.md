---
title: "Paired takedown animations in practice"
tags: [research, animation, roblox, paired, grab, combat, track-h, claude-campaign]
date: 2026-10-25
---

# Paired takedown animations in practice

**Purpose:** take the Roblox community's standard two-character "takedown" recipe and harden it for SMASH grabs (X/C/V) and G cinematics.

## Mechanism (community recipe, own words)

The most-viewed tutorial on this (1625809, 55k views, inspired by Rolve's "Right 2 Fight") does:
1. Place two dummies facing each other a fixed distance apart (5 studs recommended), noting the offset.
2. Animate both in Moon Animator (which supports several rigs on one timeline); export gives **two separate animations**, one per rig. Name the rigs clearly so the exports are identifiable.
3. At runtime on the server: face the attacker toward the victim, teleport the victim to `attackerHRP.CFrame * CFrame.new(0, 0, -5)` and face it back, load both animations, wait 0.5 s "so both load", play both, wait for the attacker's clip to end, restore movement.

Replies and later threads add:
- An extra Motor6D can join the two characters for the duration (1625809 reply), so the victim follows the attacker's root.
- Use `Animator:LoadAnimation`; one reply argued server-played Humanoid animations replicate anyway, but the deprecation note warns about replication traps.
- Moon2Cutscene (3001411) and "Moon Animator 2 to in-game" (3178584) play multi-object Moon files at runtime, replacing one rig with the player's character (`replace(index, character)`); the latter's author added StreamingEnabled support by grouping assets in one Model with ModelStreamingMode Persistent or Atomic.
- A 2025 VFX artist (3630207) disables `Humanoid.AutoRotate` during a cutscene, because shift-lock rotation still spins an anchored character on the client.

## Hardened contract for SMASH

| Step | Rule |
|---|---|
| Load | Both clips preloaded at spawn ([loading](19%20Loading%20tracks%20once%20and%20the%20Animator%20contract.md)); never "wait 0.5 s" |
| Align | Victim placed at the authored offset in the attacker's root space; ground height checked |
| Lock | AutoRotate false on both; WalkSpeed changes owned by the combat state machine, not ad-hoc |
| Start | Both tracks started in the same server step with fade 0 (or both 0.03 s) |
| Ownership | One system owns the victim's root during the hold; physics forces off |
| Duration | X/C/V hold ≤0.35 s (owner); Spider-Man X carry is a documented ~0.6 s exception |
| End | Victim released with an authored launch (knockback) or stagger; knockdown only for G |

## Failure checklist

- [ ] Victim offset differs from the authored one (hands miss).
- [ ] Clips started at different times (contact drifts by latency).
- [ ] "wait(0.5)" used as a loading strategy.
- [ ] AutoRotate left on (shift-lock spin).
- [ ] Two systems move the victim root.

## Sources and what was read

- DevForum tutorial (lead): "How to animate 2 characters and play it in-game like a takedown animation", https://devforum.roblox.com/t/1625809. First post and 8 replies read.
- DevForum resources (leads): https://devforum.roblox.com/t/3001411, https://devforum.roblox.com/t/3178584. First posts and replies read.
- DevForum (lead): https://devforum.roblox.com/t/3630207. Read (AutoRotate).
- Vault: [L5 grab and throw ledger](../R6%20Combat%20Animation/L5%20Pose%20ledger%20-%20grab%20and%20throw.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits

No paired playback was tested; network timing between attacker and victim views is Track K's domain.

## Next exercise

Local two-player test: log each client's TimePosition for both tracks at the contact marker and measure the spread.

Related: [Track H index](INDEX.md) · [Paired grab recipe](R7%20Recipe%20-%20paired%20grab%20playback.md) · [Root motion](33%20Root%20motion%20modules%20and%20HRP%20drift.md) · [Camera handback](40%20Camera%20handback%20and%20safety%20rules.md)
