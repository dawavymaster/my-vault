---
title: "Vertical routes need readable landing and exit space"
tags: [development, art, world-design]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Vertical routes need readable landing and exit space

Pathfinding distinguishes walking, jumping and other traversal requirements through agent settings and waypoints. [Official navigation guide](https://create.roblox.com/docs/characters/pathfinding).

A SMASH ledge is useful only if the player can understand how to reach it, where they will land and how they can leave. Evaluate vertical routes as a sequence of approach, ascent, landing, orientation and exit. A narrow rooftop may look exciting in a cinematic but leave no room for a fighter to recover their camera or reposition after arriving.

Keep landing surfaces visually distinct from decorative roofs that are not intended as play space. Use shape, edge treatment and route continuity rather than arbitrary invisible blockers whenever possible. Review the largest supported avatar and costume silhouette, since a head or shoulder can intersect an overhang even when the root reaches the landing. Preserve existing movement rules: research into verticality does not authorize restoring flying specials or changing grapple behavior.

The failure case is a successful ascent that places the player facing a wall, or a ledge with no readable return route that traps the fight in a cramped corner. For future validation, traverse each vertical connection from several approach angles and immediately attempt the expected follow-up movement. Inspect the camera and nearby sightlines during landing. Test bot access separately and identify routes intentionally unavailable to bots. Record one-way versus two-way connections explicitly, so decorative updates cannot accidentally turn a planned route into an inaccessible perch or an unbalanced escape location.

Related: [Discipline index](INDEX.md) · [Clearance envelopes for walking turning and dashing](Clearance%20envelopes%20for%20walking%20turning%20and%20dashing.md) · [Grapple anchors as authored route opportunities](Grapple%20anchors%20as%20authored%20route%20opportunities.md) · [Energy barrier walls and ceiling as one readable boundary](Energy%20barrier%20walls%20and%20ceiling%20as%20one%20readable%20boundary.md)

## Sources and evidence scope

- [Roblox - Pathfinding](https://create.roblox.com/docs/characters/pathfinding)
