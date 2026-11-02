---
title: 108 Parallel pursuit - directing a split fight without losing geography
date: 2026-10-26
tags: [cutscenes, staging, camera, optimization, R6]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 108 Parallel pursuit - directing a split fight without losing geography

## Inspected scene structure

The [Pawn Studios Guest Story](https://www.youtube.com/watch?v=QV5rnGcPpq8) interval 1010–1170 was examined in 24 timestamped images after an overview pass. The images place a confrontation outside a building during rain. The doorway, red trim, wet path and pink-leaved trees recur. A foreground opponent, figures near the doorway, and two arriving backpacked characters occupy different depths. Later samples show running through the trees, an opponent on the path, an apparent evasive interaction near a trunk, and figures down beside the building.

The selected local clip is the narrower 1090–1170 section. Four output-boundary images were inspected. A packet-copy trim can include a short lead-in before the requested start; it is not a frame-exact edit. Sparse samples establish the presence and layout of these beats, but not every intervening collision, route, or cut. In particular, the exact relation between the tree interaction and the final fallen figures remains a hypothesis until continuous playback is reviewed.

## Original staging method

For a new pursuit, draw a small route diagram before placing cameras. Identify the initial conflict, the exit, the pursuer's entry, a possible obstruction, and the location of the final consequence. Give each route a visible landmark. If a second pair stays behind to fight, record where that pair is while the camera follows the escape. A multi-thread sequence needs a shared clock; it cannot rely on each shot's characters waiting until the camera returns.

Block the split as a deliberate decision. One participant can look toward an exit, another can intercept, and a third can create the opening. Keep the important look and resulting movement close enough in the edit that their relationship is understandable. A reaction close-up becomes useful when the next wide shot confirms what the character noticed. Repeated close-ups without this confirmation make a chase feel like disconnected portraits.

Use the doorway as a stable orientation anchor. Establish whether the route passes left or right of it. When changing sides of the action, show a wider view or a motivated crossing before the next close action. During a turn around a tree, preserve enough of the trunk and ground to explain the route. Do not substitute a large camera whip for an unanimated change in direction.

Convert running and evasions to rigid R6 with readable whole-body lean, alternating support, and a root path that can be checked independently of the shot. Keep approved locomotion intact; a special cinematic performance is a separately scoped asset, not permission to replace the game's movement system. Do not let a planted leg skate while the camera tracks the torso. Where a body is intentionally airborne, label the departure and landing instead of applying a standing support test to the flight.

## Rain, visibility and performance

Rain should establish atmosphere while preserving the actors' outer edges. Test the darkest planned frame on the actual target display size. A moving bright streak across a face can look like a hit cue; avoid placing unrelated weather accents at the primary contact. Put distant trees and windows in lower contrast than the active silhouettes. This is an art-direction proposal, not proof that a particular Roblox effect class produced the reference rain.

For optimization, define a measurement scene with the number of visible actors, weather layers and scene lights recorded. Capture frame-time and memory before and after the weather pass on the target device. A cinematic rendered offline provides no evidence that the same arrangement meets the game's frame budget. Simplify distant weather and transparent overlap before removing the one landmark needed for route comprehension.

## Review and prompt

Request a fixed overhead or oblique witness capture for route continuity, then the directed version. Review camera cancellation and unloaded scenery using [103 Cutscene ownership - cancellation cannot restore a stale camera](103%20Cutscene%20ownership%20-%20cancellation%20cannot%20restore%20a%20stale%20camera.md) and [104 Streamed scenery - readiness is a shot requirement](104%20Streamed%20scenery%20-%20readiness%20is%20a%20shot%20requirement.md). Check that a branch's final state remains valid when the edit cuts away. A fall shown only after a cut should have an explicit authored cause in the shot plan even if it remains off screen.

Prompt: “Direct a short split pursuit with two simultaneous action branches. Provide route landmarks, branch timing and a body-only witness view. Preserve rigid R6 and approved movement. Add rain after visibility checks; measure the cost in the target scene. Report which contacts were visually verified and which still need continuous playback.”

Related production check: [112 Spectator truth - contact and powers must agree across views](112%20Spectator%20truth%20-%20contact%20and%20powers%20must%20agree%20across%20views.md).
