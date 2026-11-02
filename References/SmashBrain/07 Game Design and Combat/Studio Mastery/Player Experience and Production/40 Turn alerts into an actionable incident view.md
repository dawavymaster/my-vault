---
title: "Turn alerts into an actionable incident view"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment
implementation_tested: false
---
# Turn alerts into an actionable incident view

## Primary anchor and inspected still

Wube's Friday Facts 400 describes search, personal pins and an alert overview grouped by location. The full body was read. The [official alert still](Records/References/Factorio-Alert-Overview.png) visibly groups rows beneath Nauvis and Fulgora, uses counts and warning symbols, and highlights one row with a matching detail tooltip. The screenshot demonstrates presentation, not player comprehension or live issue resolution. [Primary account](https://www.factorio.com/blog/post/fff-400).

The five visible row counts are 12, 144, 101, 3 and 2. Their sum is 262, matching the visible aggregate badge. That arithmetic was checked locally. It establishes consistency within this illustration, not current incident totals, correct grouping logic or the behavior of the actual game.

## Original production problem

An alert should help a player decide whether to act, where to act and what remains unresolved. Repeatedly flashing the same icon can attract attention without answering any of these questions. In a management or survival game, the difference between a current condition and a historical event is especially important: one describes what is wrong now, while the other records what happened.

Define a proposed incident with an identity, category, affected context, onset, current state and available response. Then distinguish the incident from its notifications. Several notifications may refer to the same unresolved problem; one broad event may produce several distinct problems. This is an original information model, not a description of Wube's internal implementation.

## A hypothetical colony scenario

Imagine a power shortage that disables several workshops while a remote storage room is also damaged. A candidate UI lists every workshop as equally urgent and repeatedly replays a warning sound. Another groups related consequences while preserving access to each affected location. Neither is automatically correct. The reviewer must check whether grouping hides a materially different risk or helps the player understand a shared cause.

Give a future test participant the same scenario with clear task context: they are trying to keep one essential process running. Observe which information they seek and what they believe an acknowledgement means. Do not invent participant behavior or infer a preference from click counts alone. A quick dismissal may mean understanding, irritation or accidental input.

For SMASH, a match-state notice, an ability rejection and a persistent account or loadout issue have different lifetimes. Do not funnel all of them into a universal flashing panel. Preserve the approved interface and voice-subtitle treatment. Any proposed issue history should serve a specific player decision and avoid leaking information that the gameplay contract intentionally hides.

## Resolve three different endings

Acknowledged means the player has addressed the notification according to the interface's rules. Resolved means the underlying condition has ended. Expired means the notification is no longer presented. These states should not be silently conflated. If a player hides a reminder, the underlying problem may still exist; if a condition resolves itself, a stale warning should not continue to imply immediate danger.

Review what happens when a selected incident changes while its detail view is open. The destination may disappear, the count may change or the problem may move to a different state. The interface should preserve a coherent explanation rather than jumping to an unrelated item. Actual behavior requires implementation tests; this note only defines the cases.

## Audio and attention policy

Give the notification sound a narrow job: announce a new relevant condition, escalate an unresolved one under an explicit policy, or confirm a requested action. Replaying a sound on every visual refresh can make one incident seem like many. Sound ownership and repetition should therefore be reviewed with the incident state, not selected independently by an audio decorator.

Use optional filters carefully. A player who suppresses one category needs to understand the consequence and how to restore it. A hidden category should not mysteriously reappear because another screen rebuilt the list. Conversely, a global mute must not be falsely described as fixing the underlying issue. No audio was listened to or implemented here.

## Failure signatures and review gate

- **Event-condition confusion:** an old event appears to be a current failure.
- **Acknowledgement masquerades as repair:** dismissing a notice implies the system is healthy.
- **Context collapse:** a click takes the player to a different issue than the selected row.
- **Aggregation hides a decision:** a count replaces the location or type needed to respond.

Pass the proposed incident model when each state and transition has a player-facing meaning and a bounded test. Actual acceptance needs the delivered interface under concurrent updates and relevant devices. A still can establish hierarchy and visible labels only.

**Claude exercise:** “Trace this incident from onset to notification, acknowledgement and resolution. Identify where the player could confuse those states. Propose the smallest information change that resolves the confusion, then specify the event sequence that would verify it without redesigning Theme089.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Build a UI grammar around decisions rather than borders](09%20Build%20a%20UI%20grammar%20around%20decisions%20rather%20than%20borders.md), [Give important sounds a job and a concurrency budget](10%20Give%20important%20sounds%20a%20job%20and%20a%20concurrency%20budget.md), [Deliver sound assets with behavioral contracts and reviewable variants](22%20Deliver%20sound%20assets%20with%20behavioral%20contracts%20and%20reviewable%20variants.md), [Audit cohort age and funnel meaning before explaining drop-off](26%20Audit%20cohort%20age%20and%20funnel%20meaning%20before%20explaining%20drop-off.md), [Design social hubs around purposeful adjacency and voluntary lingering](35%20Design%20social%20hubs%20around%20purposeful%20adjacency%20and%20voluntary%20lingering.md), [Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks](37%20Evaluate%20Claude%20on%20delivered%20outcomes%20with%20fair%20evidence-sensitive%20tasks.md)
