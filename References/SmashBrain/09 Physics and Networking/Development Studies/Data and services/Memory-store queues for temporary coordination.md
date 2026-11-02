---
title: "Memory-store queues for temporary coordination"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Memory-store queues for temporary coordination

## SMASH production guidance

Temporary coordination data should have a different durability expectation from inventory. A matchmaking ticket, server advertisement or short-lived reservation can live in an ephemeral service if the application can recover when it expires. A purchased item or unique reward receipt needs durable storage. Write the recovery behavior before choosing the data structure.

For a future SMASH cross-server queue, a ticket should identify the player session, requested mode, creation context and expiry. A worker must revalidate that the player is still eligible before acting on an old ticket. Queue processing needs idempotent claims and completion logic; simply reading an item is not equivalent to successfully moving the player into a match.

A failure occurs when a worker disappears after reading but before completing the job. Another is a cancelled ticket returning later and reserving a slot for someone who already joined elsewhere. Use explicit operation identity and session validation, and make expiry a safety mechanism rather than the only cleanup path.

Validate abandoned workers, duplicate processing, ticket expiry, player departure and service throttling in a test environment. Observe how quickly stale reservations disappear and whether active players can still make progress. This is research for possible services, not a proposal to replace the current automatic countdown and map-vote flow or an assertion that cross-server matchmaking is installed.

Basis: Memory stores hold expiring cross-server coordination data. [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Cross-server messages as refresh hints](Cross-server%20messages%20as%20refresh%20hints.md), [Request budgets and service backpressure](Request%20budgets%20and%20service%20backpressure.md), [Idempotent transactions under ambiguous retries](Idempotent%20transactions%20under%20ambiguous%20retries.md), [Match flow](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md)
