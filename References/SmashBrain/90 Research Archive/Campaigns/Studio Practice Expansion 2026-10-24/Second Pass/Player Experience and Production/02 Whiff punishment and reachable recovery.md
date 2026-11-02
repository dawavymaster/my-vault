---
title: Whiff punishment and reachable recovery
date: 2026-10-24
tags: [smash, studio-methods, combat, recovery, risk]
type: applied-study
source_mode: primary-article-text
implementation: false
---

# Whiff punishment and reachable recovery

The historical [2XKO balance discussion](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) provides a professional context for studying interactions between movement, attacks, and strategic tradeoffs. The source capsule is in [Sources](SOURCES.md). The following recovery audit is original SMASH guidance. It does not transfer a tag fighter's frame values into an arena game or establish that any current SMASH move is punishable.

A recovery duration is not the same as an available punish. The defender needs to recognize the miss, be free to act, reach a useful position, and complete an appropriate response before the attacker regains the relevant defense. In an arena, distance and facing can dominate that sequence. A long recovery at the far end of a fast retreat may be practically safe. Conversely, a modest pause at close range may expose a deliberate commitment. Write the defender's path through space, not just the attacker's clock.

Separate three outcomes: a guaranteed punish under a specified setup, a favorable pressure opportunity, and a return to neutral. Do not label all of them punishable. A pressure opportunity might allow the defender to reclaim space without landing a hit. That can be a valid reward if the move's purpose and payoff justify it. The design review should decide which outcome it intends, then test whether the animation, movement, and combat state actually permit it. A stronger claim requires narrower conditions and stronger evidence.

Consider a hypothetical Hulk overhead slam. At close range, a lateral dodge might leave the defender beside Hulk's recovering shoulder. At maximum visible reach, retreating might avoid damage but leave the defender too far away to strike. Those situations should not silently share the same counterplay label. Prepare a distance ledger with close, middle, and edge positions. For each, list the defender's available response and the attacker's earliest relevant escape or defense. Use design-relative distances initially; replace them with measured game values only after inspecting the implementation.

An offline reasoning model can express the relationship as recognition plus response travel plus response startup compared with remaining exposure. It is a checklist, not a network prediction formula. Some stages overlap, some are state-dependent, and human recognition varies. Do not publish a precise fairness threshold derived from guessed numbers. Instead compare alternatives under the same assumptions. Variant A might reduce recovery travel while retaining timing; variant B might preserve travel but expose a clearer settle pose. Their effects on reachability differ even if the animation duration matches.

Record the miss cause. A defender deliberately stepping out of range is different from a target disappearing behind a wall or the attacker selecting the wrong opponent. Also separate successful contact recovery from whiff recovery; changing one can alter combo behavior. Check interruptions against the newest scoped rules, including permitted brief X/C/V pull or grab freezes and the defined M1 and parry durations. Do not introduce a new general stun policy in an animation proposal. The current rules remain the authority, and tests must identify the version they used.

Failure diagnosis should resist the obvious but damaging shortcut of slowing every move. If nobody punishes a large whiff, first ask whether they noticed it, could face it, had a legal route, or understood the response. If they can punish only from the developer camera, investigate player camera access. If the attacker snaps into guard while still visually committed, investigate state and pose ownership. If the response connects but does not register, investigate contact correctness. Each failure demands a different owner; adding recovery frames may mask rather than fix the defect.

The review passes when a named response is demonstrated under a named setup and when a non-punishable setup is honestly documented. It fails when the team calls a move fair because a skilled tester landed one retaliation after repeated rehearsal. Include both informed execution and first-observation readability tests. Report small samples as case evidence, not population statistics. Preserve one intentional strength and one intentional risk in the final decision so a balance adjustment does not erase character identity.

**Claude production prompt:** Audit this move's whiff exposure without changing damage first. Distinguish guaranteed retaliation, pressure, and neutral reset. Explain how distance, facing, camera access, and recovery movement affect each. Give three minimal tests, identify missing measurements, and propose the smallest change that fixes the demonstrated failure. Do not invent player reaction times or measured network results.

## Related

- [Threat maps](01%20Threat%20maps%20and%20approach%20angles.md) define where the miss occurs.
- [Scenario coverage](13%20Playtest%20coverage%20and%20risk%20selection.md) prevents a single favorable setup from becoming the verdict.
- [First-pass balance interventions](../../../../../14%20Studio%20Production/Studio%20Practice/Player%20Experience%20and%20Production/04%20Balance%20interventions%20without%20erasing%20identity.md) helps preserve identity while tuning.
- [Index](INDEX.md)


<!-- studio-second-pass-20261024-peer -->
Applied connection: [R6 kick staging and recovery](../Animation%20and%20Reference%20Lab/18%20R6%20kick%20study%20without%20borrowed%20knee%20animation.md).
<!-- /studio-second-pass-20261024-peer -->
