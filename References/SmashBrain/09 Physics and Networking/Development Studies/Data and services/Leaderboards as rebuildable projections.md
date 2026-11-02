---
title: "Leaderboards as rebuildable projections"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Leaderboards as rebuildable projections

## SMASH production guidance

A leaderboard is a public projection of progress, not the only record of that progress. Keep authoritative totals in the controlled player-data or event-settlement path, then update the ranking view with a revision-aware policy. This allows a failed leaderboard write to be retried or rebuilt without changing a player's actual rewards.

Distinguish round score, lifetime totals and displayed cached rank. A bot may appear on the current match scoreboard while having no persistent economy profile or global user ranking. Stable user identity should back persistent entries; display names and hero portraits are presentation data that can change independently.

A failure occurs when an older delayed total overwrites a newer total, making a player's rank move backward. Another is incrementing the leaderboard on every duplicate knockout notification even though the profile grant was deduplicated. Publish a committed total or uniquely identified delta through one policy and define how corrections are handled.

Validate duplicate settlement, out-of-order writes, unavailable ranking service and a rebuild from test profiles. Check that a failed read displays unavailable or stale data instead of a misleading zero rank. Bound refresh work and page traversal, and preserve the current scoreboard's human/bot distinction. Ordered storage capability does not establish the correctness of the game's scoring policy.

Basis: Ordered data stores provide sorted retrieval. [Data stores](https://create.roblox.com/docs/cloud-services/data-stores). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Request budgets and service backpressure](Request%20budgets%20and%20service%20backpressure.md), [Campaign result receipts and reward reconciliation](Campaign%20result%20receipts%20and%20reward%20reconciliation.md), [Cross-server messages as refresh hints](Cross-server%20messages%20as%20refresh%20hints.md), [Leaderboards](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Leaderboards.md)
