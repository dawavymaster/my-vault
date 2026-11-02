---
title: "Release acceptance with unresolved defects"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Release acceptance with unresolved defects

Related: [Discipline index](INDEX.md) · [Error triage by player impact](Error%20triage%20by%20player%20impact.md) · [Regression boundaries for approved behavior](Regression%20boundaries%20for%20approved%20behavior.md) · [Public release](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Public%20release.md)

A release decision needs explicit acceptance criteria and an honest defect list. Classify unresolved issues by affected behavior, severity, reproduction confidence and available mitigation. Some cosmetic defects may be acceptable for a scoped release; data loss, broken control recovery or unauthorized combat restrictions require a different decision.

Roblox's Error Report and version history support associating failures with revisions. [Error Report](https://create.roblox.com/docs/production/analytics/error-report) [Version History](https://create.roblox.com/docs/projects/version-history) The proposed SMASH handoff combines that technical context with observed gameplay evidence. It should state which candidate was tested, which approved behaviors were compared, and which scenarios were not run. Publishing remains an owner-controlled action under the project workflow.

Prepare a concise acceptance packet with normal play, interruption, multiplayer, device and service-boundary results appropriate to the change. Include rollback prerequisites and the conditions that would trigger containment after release. Do not mark an issue closed merely because a workaround exists or because a helper reported completion. Ask whether the actual failing scenario now behaves correctly in the intended environment. A release can have bounded known limitations, but those limits must be visible to the decision maker. This approach replaces unattainable promises of zero bugs with specific, reviewable confidence and a practical response when new evidence appears.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
