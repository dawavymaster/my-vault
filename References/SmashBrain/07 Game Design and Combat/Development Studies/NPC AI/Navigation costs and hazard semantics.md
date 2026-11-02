---
title: "Navigation costs and hazard semantics"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Navigation costs and hazard semantics

## SMASH production guidance

Navigation should understand why a region is undesirable. A narrow choke, temporary hazard and forbidden arena edge have different meanings. Use costs to express preference where traversal is still legal, and explicit eligibility or physical constraints where traversal must never occur. A very high cost is not a substitute for a hard safety rule if the route planner has no alternative.

For SMASH, distinguish decorative destruction from actual dangerous ground and distinguish the visible energy barrier from the playable boundary used by AI. Do not infer hazard behavior from color or VFX alone. A future navigation annotation should name its gameplay purpose, owning map generation and expiry if temporary.

A failure occurs when a modifier remains after the effect it represented is gone, making bots avoid a useful route for the rest of the match. Another is granting a navigation pass-through without implementing a corresponding legal traversal action, so the bot walks into solid geometry. Keep navigation annotations consistent with collision and combat rules.

Validate two alternative routes with different costs, a temporarily blocked route, an unavoidable hazard and cleanup after map replacement. Inspect the chosen route and actual physical traversal. This note proposes semantic navigation data, not new hazards or barrier behavior. The owner's map appearance and approved movement remain constraints for any future implementation.

Basis: Pathfinding modifiers label regions for navigation behavior. [PathfindingModifier reference](https://create.roblox.com/docs/reference/engine/classes/PathfindingModifier). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Navigation agent clearance for varied hero rigs](Navigation%20agent%20clearance%20for%20varied%20hero%20rigs.md), [Blocked-route recovery that respects forward progress](Blocked-route%20recovery%20that%20respects%20forward%20progress.md), [Terrain-aware spawn validation and separation](Terrain-aware%20spawn%20validation%20and%20separation.md), [Arena landmarks routes and visual noise](../../../14%20Studio%20Production/Knowledge/Concepts/Arena%20landmarks%20routes%20and%20visual%20noise.md)
