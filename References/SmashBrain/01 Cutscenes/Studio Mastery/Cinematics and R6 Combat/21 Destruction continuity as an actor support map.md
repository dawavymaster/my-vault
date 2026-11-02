---
title: "Destruction continuity as an actor support map"
date: 2026-10-25
type: production-study
tags:
  - smash-universe
  - cinematics
  - r6-animation
  - studio-mastery
  - session002
---

# Destruction continuity as an actor support map

## Broken scenery must remain part of the performance

A wall burst can look impressive in isolation and fail the scene because the next shot restores the wall, moves its opening, or leaves a character standing on a vanished support. Destruction is therefore a continuity and contact problem as well as an effects problem. A scene needs a stable account of what existed, what moved, what became traversable, and what the actors believe happened.

Source anchor: Disney's Frozen 2 dam paper describes effects planning with layout, shared fracture data across shots, and destruction established before final animation so feet and reactions could fit moving surfaces. The paper text was read; the film sequence was not played. The following smaller-scale plan is original and does not recommend importing a film simulation into Roblox.

## Separate four kinds of change

Record structural change, contact change, atmospheric change, and narrative change. Structural change identifies a wall opening, fallen slab, or damaged prop. Contact change identifies where a foot, hand, or object is actually supported. Atmospheric change covers dust, smoke and small debris that may dissipate. Narrative change identifies what the viewer now knows: an escape route exists, a barrier is gone, or an ally is separated.

Keep one sequence-level map for these changes, with shot-local visibility notes. A slab hidden in shot B should not be deleted merely because that camera cannot see it; it may still support an actor or cast a relevant shadow. Conversely, decorative distant fragments do not all need physical collision. Separate visual fragments from gameplay collision explicitly, and validate the intended collision outcome in a future isolated implementation test.

Physical set pieces may use meshes under current project rules. Dust, force, energy and atmospheric embellishment should use the approved nonmesh approach. The Green Lantern construct exception does not generalize to every energy fracture. Do not use a solid mesh shockwave to disguise a missing spatial plan.

## Worked exercise: a three-shot breached doorway

Shot A establishes an intact doorway, an actor on the near side, and a second actor behind a low barrier. Shot B shows a force breaking the door frame and knocking a physical panel inward. Shot C reveals the opening and the second actor's changed route. Use a small proxy set first. Name the frame, panel, floor support and low barrier so their identity persists across shots.

Before animating reactions, sketch the panel's allowed path and its settled position. Decide whether it is a threatening moving support, a harmless background object, or a traversal obstacle. If the first actor steps onto it, that contact must be planned against its motion. If nobody interacts with it, choose a simpler controlled motion that communicates the damage. Complexity should serve the scene's contact requirements.

Make an event table with intact, initial break, widest opening, panel settle and dust-clear milestones. Assign each camera shot an interval in that shared event history. Cutting to shot C must not restart the burst at local time zero. Likewise, late dust should still emerge from the established break region, not from the center of the new camera frame.

## Failure tests and approval

If the opening changes shape between angles, compare shared geometry and state before adding more debris. If an actor slides, inspect the support's transform relative to the planted foot. If the impact feels weightless, check whether the affected set and the receiver acknowledge the same event time. If the scene becomes unreadable, temporarily remove small debris and dust to examine the structural change alone.

Approve a proxy version when the same opening, panel and actor positions can be tracked through every cut, required contacts have a coherent support, and the post-event route is understood without the effects layer. Then add atmosphere and verify it reveals rather than permanently conceals the consequence. Record any deliberate continuity cheat by shot and reason. This is not a test of Roblox physics, network ownership, or destruction performance; those remain separate implementation gates.

## Sources

- [Tollec, Jenkins, Summers and Cunningham-Scott — Deconstructing Destruction](https://media.disneyanimation.com/technology/publications/2020/siggraphDestruction_2020_talk.pdf) — primary Disney SIGGRAPH 2020 paper text read, pages 1–2; film footage not reviewed.

Related:

- [Cinematics and R6 Combat index](INDEX.md)
- [05 Foot contacts and landing receivers for rigid R6](05%20Foot%20contacts%20and%20landing%20receivers%20for%20rigid%20R6.md)
- [08 Direct nonmesh VFX around the body performance](08%20Direct%20nonmesh%20VFX%20around%20the%20body%20performance.md)
- [15 Shot exits and interruption need explicit state outcomes](15%20Shot%20exits%20and%20interruption%20need%20explicit%20state%20outcomes.md)
- [16 Spatial continuity across cuts and changing combat axes](16%20Spatial%20continuity%20across%20cuts%20and%20changing%20combat%20axes.md)
- [24 First frame readiness and editorial seeking](24%20First%20frame%20readiness%20and%20editorial%20seeking.md)
- [Session 002 source and visual evidence limits](Session%20002%20evidence.md)
