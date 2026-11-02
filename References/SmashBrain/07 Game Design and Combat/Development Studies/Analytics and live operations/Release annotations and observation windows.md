---
title: "Release annotations and observation windows"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Release annotations and observation windows

Related: [Discipline index](INDEX.md) · [Dashboards organized around decisions](Dashboards%20organized%20around%20decisions.md) · [Incident learning and follow through](Incident%20learning%20and%20follow%20through.md) · [Public release](../../SMASH%20Systems/Public%20release.md)

A chart needs context about when changes reached players. Record the candidate revision, publication time, configuration rollout, asset replacement and any staged adoption boundary. Different servers may not experience the same combination at the same instant, so a single vertical line can be an approximation rather than a perfect split.

Roblox's Error Report supports version annotations, and config delivery has its own update behavior. [Error Report](https://create.roblox.com/docs/production/analytics/error-report) [Experience configs](https://create.roblox.com/docs/production/configs) The proposed SMASH release ledger connects those timelines without treating them as identical. Include relevant platform incidents or unrelated launches when they may explain a trend.

Choose observation windows suited to the question. A sudden crash increase warrants immediate investigation; a longer retention effect requires elapsed time. Compare similar traffic conditions and device categories where possible. Avoid declaring a release successful from an empty error chart before enough players exercise the changed feature. Conversely, do not blame a candidate for a pre-existing trend merely because the chart is viewed after publication. The review should state what was exposed, to whom, for how long and which metrics were mature enough to interpret. This creates a defensible follow-up record and a clear trigger for containment if new evidence contradicts the initial acceptance.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*

<!-- development:bridge -->
## Cross-discipline consequence

[Configuration snapshots between rounds](../../../14%20Studio%20Production/Development%20Studies/Production%20and%20release/Configuration%20snapshots%20between%20rounds.md) — A metric needs the rule/configuration version actually used by its match.
<!-- /development:bridge -->
