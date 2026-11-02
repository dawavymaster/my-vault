---
title: "Blocked-route recovery that respects forward progress"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Blocked-route recovery that respects forward progress

## SMASH production guidance

A path can become blocked after it was computed, especially around destruction or moving actors. React to the part of the route still ahead of the bot. A blockage behind an actor that already passed should not make it turn around or discard useful progress. Track the current waypoint and route revision so a blockage callback belongs to the correct route.

Replanning is only one response. A brief local obstruction may justify waiting or a safe short detour; a persistent wall needs a new path; an unreachable target may require a different goal. Make those decisions visible in a reason code and bound the retry loop. Disconnect the old route's listeners when replacing it.

A failure occurs when every blocked event triggers immediate computation, creating a storm as several bots crowd the same doorway. Another is repeatedly accepting the same impossible route because no one records the failed segment or timeout. Keep short-lived failure context without permanently blacklisting a route that later becomes clear.

Validate a barrier appearing ahead, debris falling behind, a temporary actor blockage and a target moving beyond the route. Inspect progress, replan count and time spent stationary. Match the current map's actual destructible collision behavior; this research does not authorize changing destruction or adding new navigation shortcuts to approved arenas.

Basis: Blocked path events can refer to waypoints behind the agent. [Path reference](https://create.roblox.com/docs/reference/engine/classes/Path). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Asynchronous path requests with stale-result rejection](Asynchronous%20path%20requests%20with%20stale-result%20rejection.md), [Stuck recovery with escalating safe choices](Stuck%20recovery%20with%20escalating%20safe%20choices.md), [Direct steering without fighting authored movement](Direct%20steering%20without%20fighting%20authored%20movement.md), [Destruction](../../SMASH%20Systems/Destruction.md)
