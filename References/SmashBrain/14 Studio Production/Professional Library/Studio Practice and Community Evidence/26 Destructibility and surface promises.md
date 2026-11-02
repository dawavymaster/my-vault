---
title: Destructibility and surface promises
date: 2026-10-24
tags: [smash, professional-library, maps, physics, readability]
type: applied-study
implementation: false
---

# Destructibility and surface promises

Evidence context: [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections); [Roblox client-server boundary guidance](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/client-server-boundary.md) (selected primary technical sections). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A surface communicates expectations before the player touches it. A thin fence may appear breakable, a heavy wall may appear protective, and a glowing barrier may imply a special rule. When the gameplay response contradicts those cues, players can misread both navigation and combat. Create a surface-promise catalog that links appearance, collision, interaction, and destruction behavior. This is a proposed review artifact, not a claim about current map implementation.

Classify surfaces by player meaning rather than only by material name. Useful classes might include reliable cover, passable decoration, destructible obstruction, climbable structure, and forbidden boundary. The actual classes must match inspected game rules. For each, record how the player recognizes it and what happens under relevant attacks. Avoid a visual language in which identical-looking objects have unrelated behaviors without explanation.

For a hypothetical warehouse arena, compare a sturdy pillar, a stack of decorative boxes, and a breakable divider. If all three use similar silhouettes and materials, players may assume they offer similar protection. The solution may be clearer construction, damage states, or placement rather than more tutorial text. Do not make every prop destructible simply to satisfy an expectation; review the gameplay and performance consequences first.

Destruction needs a state contract. Define what changes visually, what changes physically, who owns the authoritative result, and how players entering later understand the current state. A dramatic fragment effect should not imply that a collision boundary disappeared when it did not. Conversely, an invisible obstruction after destruction can break movement and targeting. Technical validation must follow current client-server and physics documentation, not a visual preview alone.

Test the transition and aftermath. Inspect attacks near the edge, repeated hits, simultaneous interactions, and cleanup of decorative debris. Determine which fragments are information-bearing and which are optional spectacle. A high-detail destruction effect can be simplified while preserving the changed route or cover state. Record measured costs rather than assuming that more simulated pieces improve realism or gameplay.

Pass when appearance, interaction, and physical state agree in the selected cases. Fail when destroyed cover remains visually intact, when decorative debris unexpectedly blocks movement, or when one client's state differs without a defined reconciliation path. Keep the catalog linked to map art reviews so later material upgrades do not erase the cues that taught the rule.

**Prompt:** Build a surface-promise catalog and test one state transition end to end. Separate visual debris from authoritative geometry. Preserve understandable cover and route changes, inspect repeated interactions, and measure cost before expanding destruction detail.

Related:
- [[23 Arena routes as contests for useful positions]]
- [[25 Spawn recovery and reengagement geometry]]
- [[30 Performance experiments with comparable scenes]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
