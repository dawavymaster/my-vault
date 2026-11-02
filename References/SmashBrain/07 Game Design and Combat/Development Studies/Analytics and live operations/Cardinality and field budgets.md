---
title: "Cardinality and field budgets"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Cardinality and field budgets

Related: [Discipline index](INDEX.md) · [Event dictionaries and semantic versioning](Event%20dictionaries%20and%20semantic%20versioning.md) · [Data minimization in gameplay analytics](Data%20minimization%20in%20gameplay%20analytics.md) · [Project constraints and evidence freshness](../../../14%20Studio%20Production/Knowledge/Concepts/Project%20constraints%20and%20evidence%20freshness.md)

A metric breakdown is useful when categories are stable and interpretable. Raw player names, arbitrary text, timestamps and ever-changing identifiers can create an enormous set of values that are difficult to aggregate and may exceed service limits. Define a small vocabulary for each analytical field before instrumentation ships.

Roblox's custom-event guidance recommends using fields for categorical breakdowns rather than proliferating event names. [Custom events](https://create.roblox.com/docs/production/analytics/custom-events) The SMASH proposal distinguishes analytical categories from operational trace identifiers. A hero category or match mode may support a decision; a unique value for every rendered particle does not belong in a product dashboard.

Review each field by asking what chart it enables, how many distinct values it can produce and what happens when an unknown value arrives. Prefer an explicit unknown category over silently inventing new spellings. Keep detailed diagnostic identifiers in an appropriately controlled troubleshooting path when needed, with minimal retention and access. Test the event dictionary against representative old and new content so a newly added hero does not break the vocabulary. This is an instrumentation design exercise, not a claim about current service quotas. Verify current limits before implementation and record the date of that check alongside the schema.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
