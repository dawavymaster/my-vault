---
title: "Keep predicted feedback from becoming duplicate feedback"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Keep predicted feedback from becoming duplicate feedback

## Primary anchor

Wube's Friday Facts 412 also describes audio and particle duplication during vehicle latency work, including a mechanism for recognizing already-performed one-time effects. The relevant body was read; the demonstrations were not watched or heard. This is a historical failure account and design precedent, not a Roblox networking implementation. The combined source capsules for this article remain bounded. [Primary account](https://www.factorio.com/blog/post/fff-412).

## Original production problem

A player can receive an early local response and a later confirmed result for the same action. If both paths independently create the full sound, flash or camera response, the action may appear to happen twice. A visually twitchy result is therefore not always an animation-curve defect. Competing causes include duplicated event presentation, conflicting animation ownership and a legitimate second action.

Before asking Claude to smooth a motion or reduce an effect, identify the event lineage. What action was requested, what presentation was provisional, what result was confirmed and what changed during reconciliation? These questions do not prescribe a particular networking architecture. They define the evidence needed to avoid repairing the wrong layer.

## A hypothetical event trace

Use a synthetic sequence with a local action token, an early presentation, a confirmation and a repeated delivery. Describe which visible or audible event each record is intended to produce. Then introduce a genuinely separate action from the same actor. A rule that simply suppresses everything occurring close together might hide the duplicate while also deleting the legitimate action.

Separate identity from similarity. Two effects can share a source, time window and appearance yet belong to different actions. Conversely, the same action can arrive with changed outcome data. The desired treatment depends on the explicit contract: preserve, amend, cancel, replace or present a distinct confirmation. A blanket debounce interval cannot be assumed correct without the actual action semantics.

For a future SMASH diagnostic, retain attacker, defender and observer traces alongside comparable playback. The current game contracts govern who can know what and when. Do not assume every observer should receive the same provisional information as the initiating player. Preserve the current R6 animation, approved movement and scoped combat rules while isolating the suspected presentation problem.

## Distinguish four failure classes

First, a duplicate action may actually have been accepted. That is a behavior issue, not just an audiovisual one. Second, one accepted action may be presented twice. Third, a single presentation may contain two overlapping tracks or sounds because cleanup failed. Fourth, the reference itself may intentionally contain a double beat. These alternatives demand different fixes and different evidence.

Use an event-to-presentation ledger for one bounded case. Record the requested action identity, observed state transition, presentation ownership and cancellation or completion. If those records do not exist, identify the missing evidence before declaring the cause. A screenshot of a bright impact cannot distinguish the alternatives.

## Review cancellation and correction

An invalidated prediction is not equivalent to an animation finishing. The player may need a clear but restrained correction, while ongoing audio or particles need a consistent end policy. Design that policy per effect family. A short one-shot sound cannot always be meaningfully taken back, whereas a sustained loop can have an explicit termination behavior.

When an authorized test environment is available, include interruption, repeated delivery, rapid legitimate actions, target disappearance and a state correction. Inspect the resulting playback and sound rather than relying only on event counters. Counters can reveal duplicate triggers, but they cannot prove that the mix is intelligible or the motion feels continuous.

## Failure signatures and acceptance

- **Smoothing hides duplication:** a curve is softened while two presentations still run.
- **Overbroad suppression:** the fix removes a legitimate rapid action because it resembles the previous one.
- **Observer leakage:** provisional information appears for a player who should not receive it.
- **Orphaned tail:** a corrected action leaves its sustained sound, camera offset or particle emission alive.

Pass a diagnosis when it distinguishes the supported cause from plausible alternatives and names the smallest relevant check. Pass a repair only after the actual behavior and presentation agree under the selected cases. No network conditions, sound playback or live script were tested here.

**Claude exercise:** “Given this trace and actual playback, determine whether the defect is duplicate acceptance, duplicate presentation, overlapping ownership or intentional timing. Cite the evidence that separates them. Propose one bounded repair and one regression case that prevents suppressing a legitimate second action.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Separate a correct hit from an understandable hit](01%20Separate%20a%20correct%20hit%20from%20an%20understandable%20hit.md), [Synchronize weapon readiness with animation and sensory feedback](16%20Synchronize%20weapon%20readiness%20with%20animation%20and%20sensory%20feedback.md), [Deliver sound assets with behavioral contracts and reviewable variants](22%20Deliver%20sound%20assets%20with%20behavioral%20contracts%20and%20reviewable%20variants.md), [Route Claude by the missing evidence rather than by a grand role title](29%20Route%20Claude%20by%20the%20missing%20evidence%20rather%20than%20by%20a%20grand%20role%20title.md), [Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks](37%20Evaluate%20Claude%20on%20delivered%20outcomes%20with%20fair%20evidence-sensitive%20tasks.md), [Make reversible actions explain their complete scope](39%20Make%20reversible%20actions%20explain%20their%20complete%20scope.md)
