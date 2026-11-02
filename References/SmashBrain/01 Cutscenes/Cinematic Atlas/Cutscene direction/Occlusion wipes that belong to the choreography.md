---
title: "Occlusion wipes that belong to the choreography"
tags: [research, cutscenes, cinematic-direction]
date: 2026-10-16
status: researched-design-proposal
implementation: false
---

# Occlusion wipes that belong to the choreography

Related: [Cutscene direction index](INDEX.md)

## Original SMASH production proposal

A cape, wing, construct or piece of architecture can briefly cover the frame and motivate a transition. The advantage is that the wipe comes from the scene's action rather than a generic editing overlay. The danger is using coverage to hide arbitrary relocation, invalid contact or a missing animation. Treat the occluder as a moving actor with a defined path, depth and relationship to the camera.

Identify why the object crosses the view. A dragon wing may sweep past because the camera is moving alongside the creature; a cape may pass during a turn; a building edge may reveal a new route as a flyer rounds it. The incoming shot should continue a compatible direction or clearly establish a deliberate change. Keep enough image on either side of the wipe for the viewer to understand which object caused it.

Separate visual concealment from production ownership. A full-frame occlusion is a useful edit opportunity, but actor transforms, effect history and camera leases still need correct transitions. Trails must not bridge unrelated locations after a hidden relocation. An outgoing scene's delayed callback must not relight the new scene. These are integration dependencies to record, not implementation changes authorized by a director's storyboard.

A failure is a black shape racing through the frame with no apparent source, followed by an opponent in a different place. Another is a wipe that works at one aspect ratio but leaves an exposed corner on mobile. Test the occluder's coverage at each supported frame shape and inspect a version with the cut temporarily removed. That version should reveal a plausible crossing rather than an arbitrary screen-sized slab. Deliver the occluder's trajectory, minimum coverage interval and incoming spatial anchor. Keep a clean hard-cut alternative for cases where the occluder or scene is unavailable; a fallback should preserve understanding without extending the ultimate or hiding a false outcome.

## Production evidence and limits

Disney’s portal paper describes layouts evolving through proxy geometry, effects refinement and adjustable lighting color. [Big Hero 6 — Into the Portal](https://media.disneyanimation.com/uploads/production/publication_asset/140/asset/BH6_Into_the_Portal.pdf)

Retrieval scope: Complete one-page primary paper read; page rendered and Figure 1 visually inspected. No film playback. The SMASH procedure above is original design synthesis and an unexecuted experiment, not a claim that the source implements or endorses it.

## Connected production decisions

- [Match cuts that preserve motion instead of only shape](Match%20cuts%20that%20preserve%20motion%20instead%20of%20only%20shape.md) — aligns the outgoing and incoming movement.
- [Cancellation must preserve what actually happened in the story](Cancellation%20must%20preserve%20what%20actually%20happened%20in%20the%20story.md) — defines truthful behavior if the wipe dependency disappears.
- [Camera clearance as a swept volume problem](../../Development%20Studies/Cinematography/Camera%20clearance%20as%20a%20swept%20volume%20problem.md) — tests the moving occluder against the complete camera path.
