---
title: "Direct nonmesh formations along a cinematic route"
date: 2026-10-25
tags: [smash-universe, cinematics, r6-animation, studio-mastery]
---

# Direct nonmesh formations along a cinematic route

## Formation is different from decoration

The Swoop paper's treatment of shared paths, individual offsets and timing provides a useful conceptual starting point for directing several moving elements. This note uses that idea as an original planning exercise. It does not claim that Disney's tool exports effects to Roblox or that its creature implementation is a nonmesh Roblox technique. The full source boundary is recorded in study 31.

A formation has relationships that the viewer can understand: one element leads, others trail, a group opens a gap, or several trajectories converge on a target. Decoration merely fills space. Before authoring a cinematic effect, decide whether the effect is showing an attack route, a gathering force, a protected area or a change in character intent. The arrangement should reveal that purpose even when emission density is low.

## Design the route and the participants separately

Create an original six-second charge-and-release exercise. A hero draws several visible energy strands inward, holds a readable charged state, then releases them toward a designated point. Draw one dominant route and two subordinate routes on a camera still. Mark where they may cross and where crossing would conceal the hands or target. This drawing is a direction artifact, not an asset to paste into the final frame.

Assign every element a role and a lifetime. A leading strand can announce direction; a delayed trail can retain the arc; a small residual cluster can mark the origin after release. Decide which elements share the same spatial path with a timing offset and which genuinely occupy different routes. Randomly rotating identical emitters does not establish these relationships.

Use existing verified Forge capabilities to realize the plan with appropriate nonmesh primitives: particles for distributed marks, beams for controlled connections, trails for motion history, and flipbooks for authored frame changes. This is a selection framework rather than a claim about an unverified export property. Before committing, inspect the actual installed plugin and runtime contract. Physical objects and approved Green Lantern constructs have their separate mesh exceptions; ordinary energy should not become a mesh shell by default.

## Keep the body performance in command

Put the charge, intention shift, release and recovery in the shared Eclipse timing contract before filling the frame. If the hand pauses to aim, the formation should help reveal that aim. If the body changes direction, decide whether the formation follows immediately, lags intentionally or breaks away. An unexplained mismatch between body and energy usually reads as a synchronization bug.

Review three views: intended camera, neutral side view and a view that exposes depth. A formation that looks like a ring in one frame may be a flat stack that collapses from the next angle. A beam that appears to contact the target might terminate far behind it. A trail can visually bridge an edit even though its emitter has teleported. These are scene questions, not problems solved by increasing brightness.

## Timing and cleanup exercise

Set a fixed baseline for the route and vary only the spacing of visible elements along it. Compare evenly distributed marks with a deliberate compressed gathering phase and a more separated release. Keep total element count unchanged so the comparison tests motion organization rather than density. Then vary lifetime while preserving the timing. Long residuals can communicate accumulated energy, but they can also obscure the recovery and next playable state.

Create a cleanup checklist at the shot boundary: no remaining unintended emitters, no trails spanning a reset, no persistent camera ownership, and no lingering sound caused by an abandoned effect. These are proposed acceptance tests; no live runtime was exercised in this session. An interruption should have a designed visible outcome and a verified resource cleanup outcome, which are related but not identical.

Accept the formation when a reviewer can identify the origin, travel direction, target and release moment without the script. If they cannot, reduce simultaneous routes, widen the negative space around the hands or shift the camera before adding detail. Ask Claude to report the exact failed reading and its repair. “More cinematic particles” is not a sufficient revision instruction because it does not identify the relationship the shot is missing.

## Sources and local evidence

- [Disney — Swoop: Animating Characters Along a Path](https://cdn.disneyanimation.com/uploads/publications/swoop-animating-characters-along-a-path/siggraph23talks-22_Swoop.pdf) — primary studio paper body read; no tool execution or footage review.

Related:

- [Direct nonmesh VFX around the body performance](08%20Direct%20nonmesh%20VFX%20around%20the%20body%20performance.md)
- [One timing contract across Eclipse Blender and Forge](10%20One%20timing%20contract%20across%20Eclipse%20Blender%20and%20Forge.md)
- [Shot exits and interruption need explicit state outcomes](15%20Shot%20exits%20and%20interruption%20need%20explicit%20state%20outcomes.md)
- [Separate trajectory shape from timing and body twist](31%20Separate%20trajectory%20shape%20from%20timing%20and%20body%20twist.md)
- [Lane index](INDEX.md)
