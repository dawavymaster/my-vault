---
title: Arena routes as contests for useful positions
date: 2026-10-24
tags: [smash, professional-library, maps, gameplay, level-design]
type: applied-study
implementation: false
---

# Arena routes as contests for useful positions

Evidence context: [Riot 2XKO production and balance account](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) (previously read primary historical studio account); [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A route matters when it changes a decision. Adding corridors, ramps, or decorative shortcuts does not automatically create strategic depth. Map each route to the useful position it offers, the information available along it, and the risk of reaching it. This produces a contest map that can be tested before detailed environment art makes layout changes expensive.

Identify a few meaningful destinations: a clear engagement lane, cover from a projectile, an escape path, a vantage point, or a safe reorientation area. These are proposed roles, not assumptions about existing SMASH maps. For each destination, list at least two approaches and what each sacrifices. If one route is faster, safer, more informative, and easier to defend, the alternatives may exist only visually.

For a hypothetical central arena platform, compare a direct ramp with a longer side approach. The ramp may expose the player but provide clear sight of the objective. The side route may conceal approach but limit awareness. Test whether these differences actually influence choices. Do not make the side route merely longer without a compensating purpose. A route's value must be judged in the context of current movement, hero abilities, and encounter scale.

Include different character capabilities without redesigning the map around every extreme. Fliers and mobile heroes may reach positions differently; the current approved movement rules remain intact. Identify whether a route is a common option, a specialized opportunity, or an unintended bypass. A special route can support identity, but it should not accidentally make an entire region irrelevant for other players. Mark the intended access contract.

Use blockout evidence to test navigation and contest timing. Observe where players pause, turn back, or converge. Ask what they expected each route to provide. A top-down diagram can reveal topology, but it cannot establish visibility or perceived safety from the player camera. Review both representations and distinguish author predictions from observed behavior. Do not infer strategic success from an attractive aerial render.

Pass when routes create understandable tradeoffs and useful positions have more than one meaningful interaction. Fail when the best route dominates every condition, when decorative clutter hides route entrances, or when a shortcut bypasses the intended encounter entirely. Keep a route rationale so later modeling and prop placement preserve the decision structure rather than filling every empty area.

**Prompt:** Map destinations, approaches, information, and risk before adding detail. Identify one dominant route and one purposeless route if present. Test the layout from actual player views using current movement rules. Preserve intentional empty space that supports decisions.

Related:
- [[24 Vertical combat and falling expectations]]
- [[25 Spawn recovery and reengagement geometry]]
- [[26 Destructibility and surface promises]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
