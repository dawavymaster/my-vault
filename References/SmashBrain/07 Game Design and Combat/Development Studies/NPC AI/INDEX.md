---
title: "NPC AI development research"
tags: [index, development, engineering]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# NPC AI

These notes answer distinct production questions for SMASH Universe. They are researched guidance, not installed changes. Follow current owner rules, inspect current scripts before any future implementation, and preserve only-G stun/knockdown, approved locomotion and the Theme089/Inked Steel UI. Proposed validation scenarios have not been run.

## Make believable decisions

Bots should hunt actively while acting on imperfect observable information and normal combat rules.

- [Bot perception with honest last-known information](Bot%20perception%20with%20honest%20last-known%20information.md)
- [Target scoring with commitment and crowd pressure](Target%20scoring%20with%20commitment%20and%20crowd%20pressure.md)
- [Tactical spacing around approved move ranges](Tactical%20spacing%20around%20approved%20move%20ranges.md)
- [Bot personalities as bounded decision policies](Bot%20personalities%20as%20bounded%20decision%20policies.md)
- [Timed parries from visible cues and imperfect reactions](Timed%20parries%20from%20visible%20cues%20and%20imperfect%20reactions.md)

## Navigate safely

Use this route for geometry, Terrain, stale routes, movement conflicts and recovery.

- [Navigation agent clearance for varied hero rigs](Navigation%20agent%20clearance%20for%20varied%20hero%20rigs.md)
- [Asynchronous path requests with stale-result rejection](Asynchronous%20path%20requests%20with%20stale-result%20rejection.md)
- [Blocked-route recovery that respects forward progress](Blocked-route%20recovery%20that%20respects%20forward%20progress.md)
- [Direct steering without fighting authored movement](Direct%20steering%20without%20fighting%20authored%20movement.md)
- [Stuck recovery with escalating safe choices](Stuck%20recovery%20with%20escalating%20safe%20choices.md)
- [Terrain-aware spawn validation and separation](Terrain-aware%20spawn%20validation%20and%20separation.md)
- [Navigation costs and hazard semantics](Navigation%20costs%20and%20hazard%20semantics.md)

## Integrate with the match

Keep actor identity, roster membership, retained cinematic rigs and economy eligibility separate.

- [Bots use the same combat policy through an adapter](Bots%20use%20the%20same%20combat%20policy%20through%20an%20adapter.md)
- [Population replacement without identity inheritance](Population%20replacement%20without%20identity%20inheritance.md)
- [Bot damage attribution and reward eligibility](Bot%20damage%20attribution%20and%20reward%20eligibility.md)

## Measure behavior and cost

Inspect effective cadence and decision reasons across real maps and multi-client lifecycles.

- [AI scheduling by perception decision and movement need](AI%20scheduling%20by%20perception%20decision%20and%20movement%20need.md)
- [Decision traces that explain why a bot hesitated](Decision%20traces%20that%20explain%20why%20a%20bot%20hesitated.md)
- [An arena AI regression matrix across maps and lifecycles](An%20arena%20AI%20regression%20matrix%20across%20maps%20and%20lifecycles.md)

## Evidence boundary

Official source links in each note establish narrowly stated platform capabilities. The proposed architecture, failure analysis and validation scenarios are original SMASH applications. Existing game notes supply dated context and must be compared with current scripts before implementation. No new runtime passes, service transactions, downloads or game changes are claimed.

Primary references used in this discipline: [Humanoid reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#MoveTo), [PathfindingModifier reference](https://create.roblox.com/docs/reference/engine/classes/PathfindingModifier), [ModuleScript reference](https://create.roblox.com/docs/reference/engine/classes/ModuleScript), [Pathfinding](https://create.roblox.com/docs/characters/pathfinding), [Path reference](https://create.roblox.com/docs/reference/engine/classes/Path), [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [Raycasting](https://create.roblox.com/docs/workspace/raycasting), [Luau table types](https://luau.org/types/tables/), [Task library](https://create.roblox.com/docs/reference/engine/libraries/task), [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes), [GlobalDataStore reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore).

Related: [Development research](../../../14%20Studio%20Production/Knowledge/Development/INDEX.md), [Production pipeline and constraints](../../../14%20Studio%20Production/Knowledge/Topics/Production%20pipeline%20and%20constraints.md)

<!-- development:specialist -->
## Specialist and cross-discipline work

[NPC AI Specialist](../../../14%20Studio%20Production/Agents/NPC%20AI%20Specialist.md) applies this research with focused retrieval, deliverables and a competency challenge. Use [Production routes](../../../14%20Studio%20Production/Knowledge/Development/Production%20routes.md) when a problem spans multiple disciplines.
<!-- /development:specialist -->
