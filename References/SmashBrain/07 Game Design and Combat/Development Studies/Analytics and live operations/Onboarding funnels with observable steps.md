---
title: "Onboarding funnels with observable steps"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Onboarding funnels with observable steps

Related: [Discipline index](INDEX.md) · [Decision first instrumentation](Decision%20first%20instrumentation.md) · [Cohort interpretation and retention windows](Cohort%20interpretation%20and%20retention%20windows.md) · [Training AI](../../SMASH%20Systems/Training%20AI.md)

An onboarding funnel should describe meaningful player progress. Choose steps that represent a new understanding or completed action: entering a controllable state, recognizing a target, making a valid attempt and completing a first exchange. A sequence of screen impressions may locate navigation friction but cannot establish that players learned the game.

Roblox funnel events track progression through defined steps; skipped later steps can imply completion of earlier ones in reporting. [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) This makes step semantics important. Do not use a funnel as proof that every individual prerequisite was independently observed unless the event design actually supports that conclusion.

For SMASH, compare a written funnel specification with a real first-session observation. Note where a player can take alternate routes or return to training, and decide whether those paths belong in one linear funnel. Keep diagnostic detail outside the main funnel when it would make interpretation confusing. Validate events after successful actions and review the first failing transition with usability evidence. A drop-off is a question to investigate, not proof that the previous screen needs brighter graphics. Preserve the approved UI and teach actual combat rules, including the special control-effect role of G, rather than adapting the game to fit a convenient analytics sequence.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
