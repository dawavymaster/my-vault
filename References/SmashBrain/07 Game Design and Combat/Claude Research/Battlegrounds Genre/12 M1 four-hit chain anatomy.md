---
title: "M1 four-hit chain anatomy"
tags: [research, battlegrounds, genre, m1, mechanic, deep-dive]
date: 2026-10-25
---
# M1 four-hit chain anatomy

**Purpose.** Break the genre's basic attack into its working parts, so each part can be tuned and animated on purpose. Read this before editing the M1 code, timings or animations.

## Mechanism, in my words
The M1 chain is a small state machine that every character shares:
1. **Startup** (JJS: 0.16-0.23 s). The attack is announced. Getting hit here cancels it.
2. **A tiny active window** (JJS: about 16 ms with an 8x8x8 stud box). The box is generous in size and short in time, which makes the hit feel instant without letting it linger.
3. **On hit:** the target is stunned (JJS about 0.75 s) and the attacker is pulled about 1 stud toward them. The pull keeps the next hit in range even if the target drifts.
4. **On block:** the attacker gets extra recovery (JJS: double). Blocking is how a defender earns a turn.
5. **Next input buffer:** holding M1 or pressing again continues the chain. The JJS tip "turn your camera about 20 degrees to extend effective range" suggests the box is placed relative to the camera or the root's facing, which players then exploit.
6. **Fourth hit:** a different property (knockback or ragdoll), chosen by vertical input (see [13](13%20M1%20finisher%20variants%20and%20vertical%20intent.md)).
7. **Downtime** (JJS and TSB: 2 s). The string can't restart, which forces a dash, an ability or a reset to neutral.

The chain works because every phase has a counter: startup loses to faster hits (M1 trading), the active box loses to a side dash, block punishes the attacker, and the fourth hit's push ends the pressure.

## Application to Smash Universe
SMASH has the same skeleton: four hits, 0.3 s hitstun, a push-back fourth hit, a 1.1 s post-combo pause, and PunchCooldown 0.42.
- **Proposal: write the M1 as an explicit phase table** in `SpiderCombat` config: startup, active, recovery-on-hit, recovery-on-whiff, recovery-on-block, pull distance, box size and offset, buffer window. One table per phase lets animators and designers talk about the same numbers. See the [Track A frame data notes](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/INDEX.md) for animation timing.
- Because SMASH's 0.3 s stun is short, the gap between hit 1 and hit 2 must be shorter than 0.3 s plus startup, or the chain breaks. Check that each M1 animation's contact frame lands inside the stun of the previous hit at normal ping.
- Keep a separate "whiffed" recovery that is slightly longer than "hit" recovery, so missing costs something.

## Failure checklist
- [ ] Hit 2 lands after the 0.3 s stun from hit 1 ends, so the defender can block in the middle of a "combo".
- [ ] The active box lingers for several frames and hits people who walked into it late.
- [ ] Blocked and whiffed M1s recover as fast as landed ones.
- [ ] The M1 animation contact frame and the server hit time disagree.
- [ ] The camera-angle range trick works far beyond the visible fist.

## Sources
- JJS combat tab (startup, active box, stun, pull, block endlag, 2 s downtime): https://jujutsu-shenanigans.fandom.com/wiki/Template:CombatTabs
- JJS Tips & Techs (M1 range extender, M1 trading): https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs
- TSB fan wiki (14 %, 2 s): https://the-strongest-battlegrounds.fandom.com/wiki/The_Strongest_Hero
- Glossary: Startup, Recovery, Link, Chain: https://glossary.infil.net/
- SMASH: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md)

## Evidence limits
JJS figures are from the wiki and were not measured; SMASH's startup and active values aren't recorded in the vault yet.

## Next exercise
Log server-side timestamps of each M1 hit in a 4-hit chain on a dummy for 20 chains at 0 ms and 150 ms simulated latency; report how many chains had a gap larger than the 0.3 s hitstun.

Related: [Track G index](INDEX.md) · [04 M1 matrix](04%20Matrix%20-%20M1%20chain%20specifications.md) · [14 M1 trading](14%20M1%20trading%20and%20the%20neutral%20game.md) · [25 Endlag](25%20Endlag%20and%20whiff%20punishment.md)
