---
title: "Request budgets and service backpressure"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Request budgets and service backpressure

## SMASH production guidance

A service budget is a changing operating condition, not a constant to paste into every script. Centralize cloud request scheduling so autosaves, purchases, leaderboards and background maintenance do not independently consume the same capacity. Observe current available budget and error classes, then delay nonurgent work before the service starts rejecting everything.

Use bounded retries with backoff and jitter for transient failures, while preserving per-key operation order. Invalid data, lost ownership and unsupported schema are not transient congestion and should not be retried forever. Reserve room for consequential saves and make queue age visible; an apparently quiet service can still hold old unsaved progress.

A failure occurs when every server retries at the same fixed interval after an outage, recreating the burst. Another is treating a successful request as proof that the next hundred will fit. Background leaderboard refreshes should degrade gracefully before profile safety does, with stale display status distinguishable from zero values.

Proposed tests should lower an internal budget in a fake adapter, inject throttle responses and restore availability gradually. Check queue growth, retry spacing, fairness and the maximum age of urgent work. Confirm cancellation removes work for closed sessions without deleting required settlement evidence. Recheck the official limits page during implementation because quotas and available controls can evolve.

Basis: Roblox documents budgets and throttling by request type. [Data store error codes and limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Autosave scheduling with dirty revisions](Autosave%20scheduling%20with%20dirty%20revisions.md), [Leaderboards as rebuildable projections](Leaderboards%20as%20rebuildable%20projections.md), [Bounded work queues for expensive operations](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Bounded%20work%20queues%20for%20expensive%20operations.md), [Performance and reliability](../../../14%20Studio%20Production/Knowledge/Topics/Performance%20and%20reliability.md)
