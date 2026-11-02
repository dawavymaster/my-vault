---
title: "Live content calendars and player trust"
tags: [development, analytics-and-live-operations]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Live content calendars and player trust

Related: [Discipline index](INDEX.md) · [Release annotations and observation windows](Release%20annotations%20and%20observation%20windows.md) · [Metric guardrails and tradeoffs](Metric%20guardrails%20and%20tradeoffs.md) · [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md)

A content calendar should coordinate design, assets, configuration, support and communication. State the player promise, start and end conditions, eligibility, fallback and what happens to unfinished progress when the event ends. A timer on the UI is only one visible piece of that contract.

Roblox configs can support timed or enabled content when the game is written to consume them. [Experience configs](https://create.roblox.com/docs/production/configs) The proposed SMASH plan does not assume an existing scheduling system. Define which clock and authoritative state determine availability, and ensure the UI reflects the server's accepted state rather than an independent optimistic countdown.

Test arriving before the event, joining near its end, reconnecting afterward and completing an action across the boundary. Verify rewards and purchases against current official rules where applicable, and do not create misleading urgency or silently change an offer's meaning. Keep a documented fallback if assets or configuration are unavailable. Coordinate the calendar with performance and QA capacity so a rushed theme update does not bypass protected combat or UI behavior. The handoff should include player-facing wording and operational checks, allowing the team to keep its promises even when a deployment or service dependency is delayed.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
