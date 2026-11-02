---
title: Strategy games and decision visibility
date: 2026-10-24
tags: [smash, professional-library, genre-strategy, ui, optimization]
type: applied-study
implementation: false
---

# Strategy games and decision visibility

Evidence context: [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text); [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections); [Roblox client-server boundary guidance](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/client-server-boundary.md) (selected primary technical sections). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A strategy game asks players to compare options over time. Its interface and simulation must make those options understandable without revealing every hidden fact or overwhelming the player with data. Define the decision horizon: immediate tactical response, medium-term positioning, or long-term investment. The chosen horizon determines what information should be prominent and what can remain available on demand.

Prototype one contested objective with two viable plans. A plan might trade speed for safety or present gain for future flexibility. Make the consequences observable enough for learning. If one plan dominates every situation, adding more units or upgrades will not necessarily create depth. First inspect why the alternative lacks a useful role. Keep proposed balance values separate from tested outcomes.

Design information layers around decisions. The player needs to know relevant resources, commitments, and threats, but not every internal variable at once. Use consistent symbols and state explanations. A detailed panel should support deeper inspection without being required for every basic action. Test whether players can explain their choice from available information rather than assuming a dense interface is inherently strategic.

For a hypothetical unit-command game, distinguish issuing an order, accepting it, executing it, and encountering a blockage. The interface should not imply success merely because an order icon appeared. Shared-state authority and validation matter where commands affect other players or resources. Inspect the actual implementation before prescribing a particular network or pathfinding architecture.

Optimization should preserve decision responsiveness at representative scale. Profile unit counts, repeated queries, simulation updates, and interface refreshes relevant to the intended game. A small demonstration may conceal scaling problems. Consider whether every system needs the same update frequency, but base changes on measurement and behavioral checks. A cheaper update schedule that produces misleading state is not an acceptable optimization.

QA should include contradictory orders, cancelled actions, unavailable routes, resource changes during a command, and recovery after interruption. Research should include players with different familiarity levels, because experienced strategists may infer conventions that newcomers do not know. Do not turn expert success into proof that the interface teaches itself.

Pass when meaningful alternatives are visible, command states are truthful, and the representative workload remains usable. Fail when information is hidden accidentally, when all choices reduce to one obvious route, or when scaling makes feedback stale. The production record should name both the intended strategic depth and the evidence supporting it.

**Prompt:** Define the decision horizon, prototype two viable plans, and expose only the information needed at each level. Validate command states and profile representative scale. Test novice and expert interpretations without assuming complexity alone creates depth.

Related:
- [[27 Modal interfaces and focus recovery]]
- [[33 Telemetry changes and comparable questions]]
- [[30 Performance experiments with comparable scenes]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
