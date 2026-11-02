---
title: "Physics collision fidelity as a contract"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Physics collision fidelity as a contract

Related: [Discipline index](INDEX.md) · [Render cost versus visual complexity](Render%20cost%20versus%20visual%20complexity.md) · [Streaming readiness and distant arenas](Streaming%20readiness%20and%20distant%20arenas.md) · [Modular kits and playable clearances](../../../14%20Studio%20Production/Knowledge/Concepts/Modular%20kits%20and%20playable%20clearances.md)

Collision geometry should represent the space a player or attack must interact with, not every decorative indentation in the visible mesh. Separate walkable surfaces, solid barriers, query-only regions and purely visual trim. An optimization that makes the map cheaper but changes where players can stand or where attacks connect alters gameplay and needs explicit evaluation.

Roblox notes that collision fidelity affects physics memory and that decorative objects may not need collision, touch or query participation. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve) Apply this selectively. A wall can be visually complex while using a simpler valid collision shape, but a curved passage may require enough detail to preserve its usable clearance. Never disable query behavior on an object merely because it is not physically collidable if gameplay still needs to detect it.

Test candidate changes with the approved movement speeds, camera behavior and representative ability paths. Include corners, slopes, steps and edges that players approach obliquely. Compare both traversal and targeting before and after. Keep a record of intentional visual/collision differences and their tolerance. Use a collision inspection view in a test copy to find hidden gaps rather than relying on one successful walk-through. The acceptance condition is equivalent playable space with lower measured cost, not just fewer polygons or a smoother-looking editor viewport.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
