---
title: "Asynchronous path requests with stale-result rejection"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Asynchronous path requests with stale-result rejection

## SMASH production guidance

Path computation should not freeze an AI decision loop, but asynchronous completion creates a freshness problem. A bot may choose a new target, die or change arena before its requested route returns. Capture the actor generation, map generation, goal identifier and request revision, then apply a result only if those facts are still current.

Coalesce superseded requests instead of queueing a route for every small target movement. Reuse a valid route while the goal remains within an intentional tolerance, and let tactical steering handle small local adjustments. The tolerance is a gameplay and performance choice to measure, not a universal engine number. Keep a shared budget so many bots do not all replan in one burst.

A failure occurs when a slow old path replaces a newer route, sending the bot backward. Another is allowing cancelled jobs to retain a destroyed rig or continue scheduling retries. Treat no-path, transient computation failure and stale cancellation as different results with different recovery actions.

Validate reversed completion order by delaying two requests for different goals, then release the older one last. Add death, bot replacement and map transition while computation is pending. Inspect the accepted request revision and active route. The historical AI budget is a useful reference point, but current performance and concurrency must be measured before any implementation change.

Basis: Path computation produces a status and waypoint result. [Path reference](https://create.roblox.com/docs/reference/engine/classes/Path). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Blocked-route recovery that respects forward progress](Blocked-route%20recovery%20that%20respects%20forward%20progress.md), [AI scheduling by perception decision and movement need](AI%20scheduling%20by%20perception%20decision%20and%20movement%20need.md), [Cancellation tokens across yielding operations](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Cancellation%20tokens%20across%20yielding%20operations.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)
