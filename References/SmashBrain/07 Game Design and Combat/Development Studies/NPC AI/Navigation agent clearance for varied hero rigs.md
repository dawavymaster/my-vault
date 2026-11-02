---
title: "Navigation agent clearance for varied hero rigs"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Navigation agent clearance for varied hero rigs

## SMASH production guidance

A route that fits a small rig may fail for a broad hero even when both use the same Humanoid movement. Treat navigation dimensions as a contract between collision geometry, rig scale and intended traversable spaces. Measure the effective collision envelope used by the game, not merely the visible accessory silhouette, then choose agent parameters consistent with that envelope.

SMASH's large roster makes one blindly copied radius risky. Group actors by meaningful movement and clearance needs if current rigs justify it, while preserving approved body designs and locomotion. Art clearances in Kahndaq alleys or around Hall of Justice statues should be evaluated against the actual active collision shape.

A failure occurs when navigation finds a route through a gap that the actor cannot physically traverse, producing repeated replans. The opposite failure is an overly conservative agent that rejects every useful route and stands still in an open-looking arena. Jump and climb permissions must match supported movement; enabling them in a path configuration does not implement the required action behavior.

Validate representative narrow, broad and tall rigs through a fixed clearance course with low ceilings, corners, stairs and slopes. Compare the navigation mesh, route status and actual movement. Record the dimensions and rig version with results. These are proposed measurements; this pass did not inspect current Studio rig collisions or change map geometry.

Basis: Path creation accepts agent dimensions and movement options. [Pathfinding](https://create.roblox.com/docs/characters/pathfinding). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Terrain-aware spawn validation and separation](Terrain-aware%20spawn%20validation%20and%20separation.md), [Blocked-route recovery that respects forward progress](Blocked-route%20recovery%20that%20respects%20forward%20progress.md), [Navigation costs and hazard semantics](Navigation%20costs%20and%20hazard%20semantics.md), [Modular kits and playable clearances](../../../14%20Studio%20Production/Knowledge/Concepts/Modular%20kits%20and%20playable%20clearances.md)
