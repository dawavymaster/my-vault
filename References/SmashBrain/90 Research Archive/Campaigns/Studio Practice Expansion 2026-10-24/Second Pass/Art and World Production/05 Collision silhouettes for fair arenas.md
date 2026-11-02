---
title: Collision silhouettes for fair arenas
date: 2026-10-24
tags: [smash, collision, maps, technical-art]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Collision silhouettes for fair arenas

## Primary source

The official [Roblox collisions guide](https://create.roblox.com/docs/workspace/collisions) distinguishes visible geometry from collision representation and explains collision filtering. Its mesh section notes that even more precise decomposition is an approximation with a cost. I read the documentation body and retrieved mesh-section text. No current Studio setting or collision behavior was tested. The gameplay/art review method below is original SMASH guidance.

## The player encounters two shapes

Players see an asset's visual shape and move against its collision shape. If those disagree at a meaningful opening or ledge, the environment feels unreliable. A highly detailed mesh can be attractive while blocking an apparently open doorway. Conversely, a thin decorative object may look like cover while offering none. Decide which surfaces communicate a gameplay promise before assigning collision behavior.

Classify each object as traversable structure, intentional blocker, usable contact surface, decorative detail or background. Some objects belong to more than one class in different regions. This classification is not a replacement for game design; it exposes assumptions that require agreement. A cinematic contact surface also needs staging accuracy even if ordinary gameplay never reaches it.

## A collision review route

Start with the approved character envelope and movement behavior. BZ1 Movement Pack 322 is the ordinary locomotion base, while fliers remain unchanged. Do not modify animation to disguise bad map geometry. Identify the expected walk, run, dash, grapple or flight route for the relevant hero class, using current gameplay rules rather than old notes.

Inspect collision visualization separately from the beauty view. Test representative openings, corners, stairs, ramps and ledges. Include diagonal approaches and transitions between pieces; an asset may work when approached head-on and snag when crossed at an angle. Keep the test route reproducible so a later geometry revision can be checked quickly.

Where a simplified collision representation is appropriate, design it around movement and contact needs. Simplification should remove irrelevant bumps without erasing meaningful cavities or barriers. More precise decomposition is not automatically the best answer. Determine whether a simpler shape, separate structural component or revised opening better expresses the intended play space.

## Worked SMASH example

A Gotham rooftop access door is framed by detailed masonry. The visible opening appears wide enough, but the player catches on an invisible protrusion. First compare the collision visualization with the frame, rather than enlarging the character's step behavior or changing the run animation. If the collision representation fills a recess that should be open, choose a structural fix appropriate to the import and gameplay design.

Now review the same doorway during a cinematic retreat. A shoulder may visually clip the frame even though the player controller passes. That is an animation/staging problem distinct from the collision blockage. Keep both findings: fixing physics does not automatically fix cinematic contact, and adjusting a cinematic pose does not fix ordinary traversal.

For a decorative street-litter cluster, ask whether collision contributes anything useful. A small visual object that repeatedly snags movement may reduce quality despite its realistic detail. For a deliberate barrier, the opposite applies: making it non-collidable to avoid snags can break the route. The classification determines the repair.

## Failure modes

Reject global switches to maximum collision fidelity without measured need. Reject invisible walls that contradict the current approved boundary treatment. Reject decorative geometry that changes combat spacing unintentionally. Watch for collision filters that accidentally affect queries or contacts differently from the intended behavior, and verify current engine behavior rather than copying historical assumptions.

Do not infer a successful traversal test from a screenshot of collision geometry. Motion, character size and approach direction matter. Do not infer all-hero correctness from one grounded character; fliers and grapple users may expose different constraints without needing their approved movement changed.

## Acceptance and direction

Accept when the visible gameplay promises agree with tested movement and contact, required openings remain usable, and the chosen representation has an explained cost/benefit. Record exact routes, character classes and conditions. No live map or collision property was changed here.

“Classify the object's gameplay role, compare visual and collision silhouettes, and test the actual route from multiple approaches. Repair the responsible geometry or representation without changing approved locomotion. Report physical traversal and cinematic contact as separate results.”

Related: [Contact topology](01%20Topology%20for%20contact%20and%20moving%20clearances.md), [Kit grammar](07%20Modular%20kits%20as%20connection%20grammars.md), [Surface effects](16%20Surface-aware%20effect%20contact%20and%20grounding.md), [Index](INDEX.md).
