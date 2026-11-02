---
title: "Daily and weekly rollover without double claims"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Daily and weekly rollover without double claims

## SMASH production guidance

A period boundary is a data transition, not merely a countdown reaching zero on the HUD. Represent daily and weekly periods with server-defined keys and record each objective's progress, completion and claim state within its period. When a profile loads after a boundary, reconcile the old period before creating the new one according to the approved quest policy.

SMASH's historical quest note describes settlement of completed unclaimed rewards at rollover. A future implementation audit must preserve that intent while checking the current writer. Manual claim and automatic settlement should share one idempotent operation identity, so racing requests cannot both grant the same reward. The UI timer is informational and cannot choose the period.

A failure occurs when two servers disagree about whether the old quest was already settled, or a delayed claim is applied to a new objective occupying the same slot. Include period and objective identifiers in the transaction, not just an array index. Distinguish a completed objective from a claimed reward and retain enough evidence to resolve retries.

Validate just-before, exactly-at and just-after boundary cases with an injected clock. Add an offline player spanning several periods, a delayed claim and a failed save during settlement. Confirm saved packs survive rollover and new objectives do not inherit unrelated old progress. Calendar rules are project policy; no new reset schedule is proposed here.

Basis: Durable records can retain period and claim state. [Data stores](https://create.roblox.com/docs/cloud-services/data-stores). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Idempotent transactions under ambiguous retries](Idempotent%20transactions%20under%20ambiguous%20retries.md), [Clock domains for cooldowns deadlines and presentation](../Networking/Clock%20domains%20for%20cooldowns%20deadlines%20and%20presentation.md), [Schema migrations that preserve old ownership](Schema%20migrations%20that%20preserve%20old%20ownership.md), [Daily and weekly quests](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Daily%20and%20weekly%20quests.md)
