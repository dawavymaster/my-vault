---
title: Surface-aware effect contact and grounding
date: 2026-10-24
tags: [smash, vfx, spatial, contact]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Surface-aware effect contact and grounding

## Verified API evidence

Roblox's [raycasting documentation](https://create.roblox.com/docs/workspace/raycasting) describes filtered spatial queries returning hit position, surface normal, material and instance, or no result. The direction vector's magnitude determines query length. It also warns that client streaming can omit distant targets and that visual imposters are not raycast targets. This page was read; no query or effect was executed in the live game.

## Contact is a relationship, not a downward assumption

A burst that works on a flat test floor can fail on a wall, slope, stair or moving platform. Treat the contact record as a relationship between an action and a particular surface. Its position locates the event, its orientation tells the effect which way the surface faces, and its material family informs the response. A floor-only orientation should be an explicit restriction, not an accidental default.

First decide whether the event is genuinely surface-dependent. A hand aura should not relocate itself onto the nearest wall simply because a ray found one. A projectile impact needs a contact position; a free-space release may not. The action's validated event data should determine which visual procedure is used. A client-side decorative query must not become an accidental authority for damage, range or target selection.

## Build the contact contract

Document the query's intended origin, direction, permitted range and filtering responsibilities before writing code. Exclude the emitting character or decorative elements where appropriate. State whether water and moving surfaces matter. The exact filter must match the action; copying an unrelated downward ray is not a reliable grounding system.

For a successful hit, choose an effect orientation from the surface normal plus a deliberate tangent direction. A normal alone does not explain every rotational choice around that axis. Use the incoming direction or another stable authored reference to establish a consistent spread. Handle near-parallel or degenerate directions explicitly rather than letting tiny numerical differences produce visible flips.

Decide whether the event remains in world space or follows the contacted object. Dust released into the air and a mark attached to a moving panel have different ownership. Capture the relationship needed by each layer rather than attaching the complete effect indiscriminately. Also state what happens if the surface disappears, streams out or changes state before the visual finishes.

No hit is a valid outcome. Specify whether the presentation falls back to an airborne release, skips the contact layer or uses an already validated event position. Do not place effects at the world origin, reuse a stale hit or silently expand query distance until something is found. A conservative fallback can be visually modest while keeping event meaning correct.

## Worked Spider-Man and Hulk examples

A web strand meeting a sloped wall should terminate at a deliberate contact and maintain the relation between wrist, travel and attachment. The contact's orientation can guide a non-mesh spread of web texture or spatial lines. The endpoint should not float outward to avoid clipping without an intentional offset policy. A cinematic close-up must show that offset is small enough to retain the attachment illusion.

For Hulk's ground strike, distinguish the body's contact from the surrounding response. A sloped surface should not produce a horizontal dust ring that cuts through the hillside. Direct the response using the local surface orientation and the incoming force, then vary dust and debris-like particles by an authored material family. Do not introduce mesh chunks merely because the surface is rocky; this project requires non-mesh effects outside its explicit exception.

Hulk's visual response must not change his approved base avatar, movement pack, combat timing or ability semantics. If the implementation cannot support the proposed contact treatment, report that constraint and retain a simpler correct effect rather than inventing a tested capability.

## Deliberate failure tests

Use a compact review set: flat floor, tilted floor, vertical wall, thin edge, moving surface and no eligible hit. Add a case where the emitting actor would be the first query target unless excluded. Inspect both the owner and opponent cameras. Compare event origin, contact orientation, cleanup and fallback across cases.

Reject one-frame orientation flips, effects inherited by the wrong object, stale contacts after an interrupted action, and permanent emitters after the surface is removed. Acceptance needs actual implementation tests, including ordinary playback and interrupted lifecycles. This document records a researched design and test plan, not successful execution.

## Claude direction

“State the contact contract before implementation. Separate validated gameplay events from decorative queries. Test floors, walls, slopes, moving surfaces and no-hit behavior. Show orientation and attachment ownership clearly; never hide a missing hit with a stale position or uncontrolled search.”

Related: [Collision](05%20Collision%20silhouettes%20for%20fair%20arenas.md), [Cutscene scale](15%20Cutscene%20effects%20with%20visible%20cause%20and%20scale.md), [Material foley](17%20Material%20foley%20and%20action%20state%20rhythms.md), [Index](INDEX.md).
