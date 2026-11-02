---
title: Map blockouts and reference fidelity
date: 2026-10-24
tags: [studio-practice, level-design, modeling, environment, references]
status: researched-proposed-method
implementation: false
---

# Map blockouts and reference fidelity

Related: [Study index](INDEX.md) · [Reference review](11%20Reference%20fidelity%20and%20production%20reviews.md) · [Attention hierarchy](07%20Combat%20attention%20and%20UI%20hierarchy.md)

## Primary evidence and its limits

VALORANT's Ascent article describes an initial goal and constraints, repeated greybox playtests, a block-in phase joining art with navigation, and later detailed art production. Architectural landmarks supported orientation, while detail placement protected character readability. The transferable lesson is staged uncertainty reduction, not importing a tactical-shooter layout or its dimensions into an arena fighter. [Chris Carney and Salvatore Garrozzo, The Birth of Ascent, 2020-07-20](https://playvalorant.com/en-us/news/dev/the-birth-of-ascent/). Article text was read; no map was played during this study.

## Original SMASH map contract

Write a map's encounter promise before modeling detail. Specify where players recognize one another, where approaches diverge, where pressure can be broken, and where a returning player can rejoin meaningfully. A large map is not automatically explorable in a useful way. If ordinary locomotion takes too long to return to a fight, visual scale may be fighting the game loop.

Represent the proposed arena as a graph of encounter spaces and connections. Each connection has a traversal time measured later using approved locomotion, a visibility condition and a purpose. Mark dead ends, places with several simultaneous approach angles, and locations where the camera may collide or lose the opponent. This is a testable plan, not permission to modify the live map.

For imported art, preserve a separate geometry contract: scale convention, pivot, collision proxy, modular seam, entrance clearance and naming. A beautiful Blender model can fail because its gameplay boundaries are unclear. A low-detail blockout can establish useful dimensions before materials consume the budget. Keep source artwork, authored model and final runtime appearance as different evidence layers.

## Worked example: industrial courtyard

Imagine an approved courtyard brief with a central landmark, two side approaches and elevated background structures. The proposed landmark is an orientation anchor, not an excuse to fill the center with unbroken collision. Produce a simple massing model first. Test whether two players can circle without losing all contextual landmarks and whether a third approach creates manageable pressure rather than permanent surprise.

For reference fidelity, identify five observable relationships: landmark height relative to avatar, width of the main opening, spacing of facade bays, material-value hierarchy and silhouette against the sky. Match camera position and focal length as closely as possible before judging proportions. If a source image is perspective-distorted, record the uncertainty instead of measuring pixels as physical dimensions.

Next review from the ordinary player camera. A reference may look excellent from a low cinematic angle but bury the opponent in background clutter at combat height. Keep the recognizable facade rhythm and larger masses while simplifying competing detail near the action. This is a deliberate adaptation decision that belongs in the review log, not an undocumented deviation passed off as exact replication.

## Stage gates and tests

At the layout gate, ask whether the route graph supports the intended approach and reset choices. At the massing gate, compare major silhouette and proportion anchors against references. At the material gate, compare roughness, value grouping and scale under neutral light before dramatic grading. At the runtime gate, inspect collisions, camera behavior, streaming and target-device performance. Passing an earlier gate never proves a later one.

Use paired images with the same camera for shape review and continuous gameplay capture for traversal. Record distance and timing in the build being tested. Do not call a map optimized because a Blender viewport is fast. Do not replace readable cover with non-colliding decorative shapes unless the player-facing boundary remains understandable.

## Failure signatures and acceptance

Failure signatures include polished props surrounding untested routes, repeated assets with inconsistent scale, invisible collision margins, and landmark imitation that preserves color but loses proportions. Another is judging fidelity solely from a beauty render with hidden seams and no avatar for scale.

A map proposal passes its current gate only when the named uncertainty has evidence. Layout needs traversal and encounter evidence; fidelity needs matched views and a deviation list; performance needs actual profiling later. A final handoff must preserve approved locomotion and explain any intentional visual compromise. No map edits, runtime checks or reference-image measurements were performed in this written study.

## Useful connections

- [Map and mode questions](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Game%20design/Map%20and%20mode%20compatibility%20questions.md)
- [Spawn reengagement](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Game%20design/Spawn%20placement%20as%20reengagement%20design.md)
- [Reference fidelity and production reviews](11%20Reference%20fidelity%20and%20production%20reviews.md)
- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
