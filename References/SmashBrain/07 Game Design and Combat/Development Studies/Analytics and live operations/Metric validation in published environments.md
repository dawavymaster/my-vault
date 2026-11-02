---
title: "Metric validation in published environments"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Metric validation in published environments

Related: [Discipline index](INDEX.md) · [Confirmed outcomes and event integrity](Confirmed%20outcomes%20and%20event%20integrity.md) · [Event dictionaries and semantic versioning](Event%20dictionaries%20and%20semantic%20versioning.md) · [Testing](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md)

Instrumentation needs its own verification. Write a known sequence with expected events and values, execute it in the environment the service supports, and reconcile received data before interpreting dashboards. A missing chart can reflect eligibility, delay, permissions or a producer bug rather than a player behavior change.

Roblox states that custom and funnel events are sent from server scripts in published games, not from Studio or client scripts. [Custom events](https://create.roblox.com/docs/production/analytics/custom-events) [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) This research task does not publish or run such a check. The proposed validation separates local schema tests from owner-authorized service integration and clearly labels the evidence from each.

Use a small controlled set of actions: one successful operation, one rejected operation, one retry and one canceled activity. Verify event identity, unit and allowed fields. Check near-term event inspection where available before waiting for aggregated charts, and account for the documented reporting delay. Do not repeatedly generate artificial traffic in production to force a metric to appear. Record the build, environment, timestamp and expected count so the result can be audited. Only after this reconciliation should the team rely on the metric for a rollout or product decision. A syntactically correct analytics call is preparation, not proof that meaningful data reached the intended report.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
