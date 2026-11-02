---
title: "Sightline corridors and cover that agree with queries"
tags: [development, art, world-design]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Sightline corridors and cover that agree with queries

Raycasting supports filtered spatial visibility checks. [Official raycasting guide](https://create.roblox.com/docs/workspace/raycasting).

SMASH sightlines should be evaluated from fighter height and relevant camera positions, not only from a top-down map. A low planter can block a ray from the torso while leaving a head visible; a decorative gap can look shootable while its collision approximation closes it. Define which surfaces are intended to provide cover and which are visual framing only.

Create a sightline diagram for major approach routes and likely engagement points. Include diagonal views through intersections, openings beneath monorails and views from elevated ledges. A long uninterrupted corridor may favor certain ranged presentations, while too many tiny blockers can make target acquisition confusing. The correct balance requires gameplay review; the art note should expose the spatial consequences rather than prescribe unapproved combat changes.

The failure case is an alley that appears open but rejects shots because an invisible collision hull spans its decorative arch. Another is foliage that fully hides a fighter while allowing every query through, creating an unexpected visibility advantage. For future validation, compare the player's rendered view with the specific query filters used by the relevant system after live inspection. Sample several points on the target instead of treating one center ray as complete visual visibility. Record intentional discrepancies and explain them in the map brief. A visually coherent cover language should help players predict what blocks movement, what blocks attacks and what merely decorates the scene.

Related: [Discipline index](INDEX.md) · [Reserving camera space inside detailed architecture](Reserving%20camera%20space%20inside%20detailed%20architecture.md) · [Route choices with distinct costs and information](Route%20choices%20with%20distinct%20costs%20and%20information.md) · [Spawn approaches that reveal choices before exposure](Spawn%20approaches%20that%20reveal%20choices%20before%20exposure.md)

## Sources and evidence scope

- [Roblox - Raycasting](https://create.roblox.com/docs/workspace/raycasting)

<!-- development:bridge -->
## Cross-discipline consequence

[Bot perception with honest last-known information](../../../../07%20Game%20Design%20and%20Combat/Development%20Studies/NPC%20AI/Bot%20perception%20with%20honest%20last-known%20information.md) — Visible cover must agree with what AI perception can legitimately observe.
<!-- /development:bridge -->
