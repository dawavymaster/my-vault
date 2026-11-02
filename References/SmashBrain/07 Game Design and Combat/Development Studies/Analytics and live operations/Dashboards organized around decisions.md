---
title: "Dashboards organized around decisions"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Dashboards organized around decisions

Related: [Discipline index](INDEX.md) · [Event dictionaries and semantic versioning](Event%20dictionaries%20and%20semantic%20versioning.md) · [Alert ownership and actionable thresholds](Alert%20ownership%20and%20actionable%20thresholds.md) · [Public release](../../SMASH%20Systems/Public%20release.md)

A dashboard should help someone decide what to investigate or do next. Group related measures around a question such as “Can new players reach a first match?” or “Did this release harm mobile stability?” Avoid a wall of impressive charts without owners, definitions or action paths.

Roblox custom dashboards can combine selected metrics and share them with teammates who have analytics permission. [Custom dashboards](https://create.roblox.com/docs/production/analytics/custom-dashboards) The proposed SMASH layout includes a decision title, primary measure, relevant breakdowns, release annotations and links to the event dictionary. Keep access appropriate to the information shown.

For each panel, write the action that an unusual value would trigger. An error increase should lead to a reproducible investigation, while a retention change may require cohort analysis and patience for the observation window. Do not place incompatible units on a shared comparison without explanation. Review the dashboard with a teammate who did not build it and ask them to interpret a known scenario. Remove charts that duplicate information without helping a decision. A useful dashboard remains compact enough to use during an incident and explicit enough that a later contributor does not mistake a missing metric, delayed chart or small sample for a healthy system.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
