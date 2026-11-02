---
title: "Terrain-aware spawn validation and separation"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Terrain-aware spawn validation and separation

## SMASH production guidance

A valid spawn needs more than a named marker. Check supporting ground, clearance for the actor's collision envelope, slope, arena membership and separation from active fighters. Include Terrain in the intended query world when an arena uses it. The historical Kahndaq repair is a useful warning that a filter limited to the map model can miss legitimate sand ground.

Treat a candidate as a proposal until the actor is actually placed. World state can change while costume loading or other asynchronous work completes, so revalidate immediately before activation. Keep spawn protection and combat eligibility separate from physical placement; a visible rig should not become attackable before its lifecycle is ready.

A failure occurs when the ground probe hits a decorative roof or temporary effect and spawns the bot above the fight. Another is several concurrent spawns all choosing the same apparently empty point before any of them commits. Reserve candidate occupancy or include pending placements in the separation check.

Validate part floors, Terrain, slopes, low ceilings, occupied markers and points near arena bounds. Test both small and broad representative rigs. Record the hit instance, material and normal for rejected candidates during diagnosis. No spawn points or map offsets were changed here; current geometry and collision filters must be inspected before applying any proposed repair.

Basis: Raycasts can hit Terrain and report surface normals. [Raycasting](https://create.roblox.com/docs/workspace/raycasting). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Navigation agent clearance for varied hero rigs](Navigation%20agent%20clearance%20for%20varied%20hero%20rigs.md), [Navigation costs and hazard semantics](Navigation%20costs%20and%20hazard%20semantics.md), [Population replacement without identity inheritance](Population%20replacement%20without%20identity%20inheritance.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)
