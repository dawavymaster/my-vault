---
title: "Cohort interpretation and retention windows"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Cohort interpretation and retention windows

Related: [Discipline index](INDEX.md) · [Experiment hypotheses and guardrails](Experiment%20hypotheses%20and%20guardrails.md) · [Acquisition quality beyond raw joins](Acquisition%20quality%20beyond%20raw%20joins.md) · [Public release](../../SMASH%20Systems/Public%20release.md)

Retention compares people who began under particular conditions, not simply everyone online on a later day. Record the cohort definition, first-play period and observation window before comparing values. A recent cohort may not yet have had time to reach the day being measured, and a large returning population can hide a poor first experience for new players.

Roblox defines retention cohorts from first play and provides day-based and weekly views. [Retention](https://create.roblox.com/docs/production/analytics/retention) The SMASH proposal pairs those views with release dates, acquisition context and device mix. Do not interpret a raw before/after change as proof that the most recent feature caused it.

For an onboarding improvement, compare cohorts with enough elapsed time for the intended window and inspect whether their entry sources changed. Separate new and returning-player questions. Use a focused qualitative review to understand why players leave or return; retention alone does not reveal the mechanism. Report uncertainty when the sample is small or when several changes shipped together. Avoid setting an invented universal target because another popular game achieved a different audience mix. A useful conclusion states which cohort changed, what alternative explanations remain and which next experiment could distinguish them.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
