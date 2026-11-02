---
title: "Population replacement without identity inheritance"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Population replacement without identity inheritance

## SMASH production guidance

A filler bot occupies a population slot, but that slot is not a transferable player identity. When a human arrives, retire the bot's roster membership and create the human's own participation record. Do not copy the bot's hero, health, score, inventory or combat history. A cinematic may retain the old rig temporarily while its slot is already gone.

Separate desired population, active roster, pending spawn jobs and retained presentation rigs. Otherwise a slow costume load can create an extra bot after enough humans have joined, or a dead bot can be counted as absent even though its slot is reserved for respawn. Reconcile population through a generation-aware policy rather than ad hoc additions in several event handlers.

A failure occurs when retiring a bot triggers the ordinary death-reward path, giving a free knockout. Another is a delayed respawn callback recreating a retired bot in the human's slot. Retirement must cancel future work and use a distinct reason from an earned death.

Validate simultaneous joins and leaves, human arrival during costume loading, replacement during a cinematic, and departure during results. Inspect roster count, score rows, reward outcomes and pending jobs. The historical six-slot rule is a project record to verify, not a new recommendation. This research preserves the owner's no-inheritance expectation and does not change population settings.

Basis: Scheduled bot work needs explicit cancellation and lifetime ownership. [Task library](https://create.roblox.com/docs/reference/engine/libraries/task). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Actor generations prevent stale network actions](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Actor%20generations%20prevent%20stale%20network%20actions.md), [Asynchronous path requests with stale-result rejection](Asynchronous%20path%20requests%20with%20stale-result%20rejection.md), [Bot damage attribution and reward eligibility](Bot%20damage%20attribution%20and%20reward%20eligibility.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)
