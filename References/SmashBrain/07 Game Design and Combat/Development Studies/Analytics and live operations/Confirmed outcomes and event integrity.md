---
title: "Confirmed outcomes and event integrity"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Confirmed outcomes and event integrity

Related: [Discipline index](INDEX.md) · [Event dictionaries and semantic versioning](Event%20dictionaries%20and%20semantic%20versioning.md) · [Metric validation in published environments](Metric%20validation%20in%20published%20environments.md) · [Data and persistence](../../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md)

Analytics should reflect the state being measured, not merely the request to reach it. A purchase attempt, accepted purchase and delivered reward are distinct observations. If a client can report success without server verification, both the game and its metrics can become misleading.

Roblox recommends recording successful operations after their completion and validating client-triggered analytics. [Analytics event types](https://create.roblox.com/docs/production/analytics/event-types) [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) The SMASH proposal assigns each important event to the system that knows the outcome. Keep diagnostic attempts separate when they are useful, with names that cannot be confused with accepted results.

Test a normal completion, a rejection, a retry and a delayed duplicate. Compare the final player state with the expected event sequence. If a reward is granted once but the event appears twice, determine whether the analysis should deduplicate by operation identity or the producer should avoid duplicate emission. Do not change transaction correctness simply to make a chart cleaner. Record how missing analytics differs from a failed gameplay operation: telemetry failure must not accidentally revoke an otherwise valid outcome. The acceptance criterion is a documented relationship between state transitions and events, with gaps visible rather than concealed by optimistic client reports.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*

<!-- development:bridge -->
## Cross-discipline consequence

[Result events after authoritative mutation](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Result%20events%20after%20authoritative%20mutation.md) — Telemetry meaning depends on when authoritative state actually changes.
<!-- /development:bridge -->
