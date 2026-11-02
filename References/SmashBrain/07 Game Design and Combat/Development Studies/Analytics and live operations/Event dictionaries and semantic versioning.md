---
title: "Event dictionaries and semantic versioning"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Event dictionaries and semantic versioning

Related: [Discipline index](INDEX.md) · [Decision first instrumentation](Decision%20first%20instrumentation.md) · [Cardinality and field budgets](Cardinality%20and%20field%20budgets.md) · [Project constraints and evidence freshness](../../../14%20Studio%20Production/Knowledge/Concepts/Project%20constraints%20and%20evidence%20freshness.md)

Event names become an interface between code and analysis. Define what each event means, when it fires, which unit a numeric value uses and which fields are allowed. A chart becomes misleading if the same event means “button pressed” in one revision and “reward granted” in another.

Roblox custom events support counts, values and custom fields. [Custom events](https://create.roblox.com/docs/production/analytics/custom-events) The proposed SMASH dictionary preserves stable meaning and records intentional changes. Prefer a bounded category field for a meaningful breakdown over generating a separate event name for every hero, map and temporary state. Avoid adding raw free text that cannot be interpreted consistently.

Before changing an event, identify dashboards and decisions that depend on it. If meaning changes substantially, separate the new series or annotate the break clearly rather than comparing incompatible periods. Review units carefully: seconds, milliseconds, attempts and players are not interchangeable. Test with a small known sequence and reconcile expected counts with received events. Include rejected and repeated operations so the dictionary specifies whether they are separate diagnostics or excluded from successful outcomes. A reliable dictionary makes metrics readable months later, when the person examining a trend may not know the original implementation or conversation.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
