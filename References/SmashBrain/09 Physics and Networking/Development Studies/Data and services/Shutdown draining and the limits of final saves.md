---
title: "Shutdown draining and the limits of final saves"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Shutdown draining and the limits of final saves

## SMASH production guidance

The final server shutdown is a poor time to discover that every profile has a long queue of old writes. Periodic saving should limit unsaved progress, while shutdown coordinates a bounded final drain. Stop accepting new consequential operations, capture current dirty revisions, prioritize required settlement and ownership release, and observe which writes actually complete.

One writer should own each profile through shutdown. Leave handlers and global shutdown handlers may overlap; they must not start competing saves or release ownership twice. A completed older write does not prove the latest revision is durable. Keep saved revision, pending revision and lease state separately inspectable.

A failure occurs when cleanup waits serially for every player, consuming the available shutdown window before later profiles are attempted. Unbounded concurrency is also unsafe because it can exhaust service capacity. Use measured bounded concurrency and an explicit policy for superseded snapshots, while preserving operations whose ordering matters.

Validate a simulated shutdown with clean profiles, dirty profiles, queued retries, failed-load fallback profiles and a player leaving simultaneously. Inspect final stored revisions and ownership tokens. Treat a server crash as a separate case that may bypass orderly cleanup; autosaves and durable transaction design must carry that risk. No guarantee of lossless shutdown can be inferred from merely registering a close callback.

Basis: Player-data shutdown handling must account for queued writes. [Player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Autosave scheduling with dirty revisions](Autosave%20scheduling%20with%20dirty%20revisions.md), [Session leases and stale-writer fencing](Session%20leases%20and%20stale-writer%20fencing.md), [Request budgets and service backpressure](Request%20budgets%20and%20service%20backpressure.md), [Data and persistence](../../SMASH%20Production/Data%20and%20persistence.md)
