---
title: "Decision first instrumentation"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Decision first instrumentation

Related: [Discipline index](INDEX.md) · [Event dictionaries and semantic versioning](Event%20dictionaries%20and%20semantic%20versioning.md) · [Metric guardrails and tradeoffs](Metric%20guardrails%20and%20tradeoffs.md) · [Match flow](../../SMASH%20Systems/Match%20flow.md)

An event should answer a question that can change a production decision. Start with the decision, then define the observation needed to support it. “Track everything” creates noisy data, extra work and ambiguous interpretation. For example, deciding whether players understand a dodge tutorial requires evidence of a meaningful attempt and its outcome, not simply a count of tutorial panel openings.

Roblox offers economy, funnel and custom event families. [Analytics event types](https://create.roblox.com/docs/production/analytics/event-types) Choose the family that matches the question and record the exact completion condition. Keep a compact specification with event name, owner, allowed fields, value unit, deduplication rule and the action the team would take if the metric changes.

For SMASH, distinguish engagement with a feature from successful understanding of it. A long time in a menu can indicate interest, confusion or an unattended device. Pair quantitative data with a focused usability observation before concluding which explanation is correct. Validate the event against a known sequence in an appropriate test environment and inspect whether repeated requests inflate it. Do not collect extra personal information merely because the event supports arbitrary fields. The best instrumentation plan is small enough to audit and explicit enough that a future developer can explain why each event exists.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
