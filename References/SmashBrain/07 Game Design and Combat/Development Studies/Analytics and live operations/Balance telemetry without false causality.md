---
title: "Balance telemetry without false causality"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Balance telemetry without false causality

Related: [Discipline index](INDEX.md) · [Event dictionaries and semantic versioning](Event%20dictionaries%20and%20semantic%20versioning.md) · [Metric guardrails and tradeoffs](Metric%20guardrails%20and%20tradeoffs.md) · [Ultimates and cutscenes system](../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md)

A hero's win rate reflects more than the hero. Player skill, team composition, map, input method, matchup and selection habits can all affect the result. Before proposing a balance change, define which comparison the data actually supports and whether the sample covers the relevant conditions.

Roblox custom events and fields provide ways to record structured gameplay observations. [Custom events](https://create.roblox.com/docs/production/analytics/custom-events) The SMASH proposal uses a small approved set of match descriptors and accepted outcomes. Avoid collecting a noisy event for every animation frame. Keep telemetry tied to current ability versions so historical and revised moves are not silently combined.

Inspect usage and outcome together. A rarely selected character used mostly by experts should not be compared naively with a starter hero played by everyone. Pair the data with replay or focused observation of representative exchanges. Preserve the owner-approved rules, including G-only stun/knockdown, while evaluating whether a problem is actual power, unclear feedback or a matchup-specific interaction. State uncertainty for sparse categories and resist tuning on tiny samples. The next action may be a targeted test, a readability fix or improved onboarding rather than changing damage. Telemetry is evidence for a hypothesis, not an automatic balance designer.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
