---
title: "Recurring sessions and funnel identity"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Recurring sessions and funnel identity

Related: [Discipline index](INDEX.md) · [Onboarding funnels with observable steps](Onboarding%20funnels%20with%20observable%20steps.md) · [Event dictionaries and semantic versioning](Event%20dictionaries%20and%20semantic%20versioning.md) · [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)

A recurring activity needs a definition of one attempt. Opening the shop twice, replaying a training lesson and joining another match are different session boundaries. If all occurrences share one identity, the data can merge unrelated attempts; if every small action creates a new identity, the funnel can fragment into meaningless pieces.

Roblox uses funnelSessionId to distinguish repeated funnel sessions. [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) The proposed SMASH design ties the identifier to a meaningful activity lifecycle. Document when it starts, when it ends, whether it survives a reconnect and how a canceled attempt is represented. Avoid embedding unnecessary personal data in identifiers.

Test two attempts in one play session, a canceled first attempt followed by a successful second, and a disconnect between steps. Compare the expected journeys with the reported result. Keep the activity identity separate from the gameplay transaction identity where they serve different purposes. A player can browse several times before one purchase, and treating each browse as a failed transaction would distort the question. Record any platform reporting behavior that limits interpretation rather than assuming unlimited historical session tracking. The goal is a consistent unit of analysis that supports a specific product decision and can be explained without reconstructing raw logs.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
