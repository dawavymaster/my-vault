---
title: An environment handoff must preserve the playable contract
tags: [maps, modeling, gameplay, testing, handoff]
date: 2026-10-26
---
# An environment handoff must preserve the playable contract

## Primary anchor and its boundary

Roblox's greyboxing curriculum uses simple shapes to investigate traversal, scale and sightline problems before polish. Its example is a three-lane team laser-tag environment, with placeholder materials and layout testing. That example does not establish that every fighter arena, horror game or racing game should use three lanes. [Roblox curriculum](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment).

## Original handoff problem

An environment can become less playable while looking more finished. A beveled doorway can reduce clearance. A decorative post can catch a character at a turn. A new balcony can change who sees whom. A camera-facing facade can look solid while the actual collision uses a different outline. Treat these as changes to the playable contract rather than harmless visual decoration.

Before art production, record the current spaces that matter: entrances, traversal routes, important sightlines, interaction approaches and camera return locations. Use the actual approved game behavior when measuring them. Research notes are not a substitute for inspecting current implementation in an authorized task. This session did not inspect or modify the live map.

## A minimal change register

For each replacement asset, describe the visible boundary, intended collision boundary and important pivots. State whether it occupies the same space as the blockout and whether any extra protrusion enters a route. Include a comparison view from an approach direction, not only a front elevation. A visually small difference can matter if it occurs exactly where the player turns or lands.

Keep decoration and interaction roles explicit. A decorative door should not imply an enterable room unless the design supports that expectation. A visible ramp should not invite traversal if collision blocks it without a readable reason. These are player-experience questions to investigate, not a blanket requirement that every visible object be usable.

## Check changes with the relevant movement

The appropriate test depends on the genre and mechanic. A fighter arena needs spacing, evasive movement, ability visibility and recovery checks. A horror corridor may prioritize constrained views, readable escape routes and the reliability of intended concealment. A vehicle space needs turning clearance, speed-dependent visibility and collision continuity. Do not transfer a successful test from one genre as proof for another.

For SMASH, use current approved movement and the current dated combat exceptions. Do not change gravity, dash behavior or collision response merely to make a new decorative asset easier to traverse. If the new art needs a mechanical change, record the conflict for review rather than silently changing both and losing the baseline.

## A proposed acceptance packet

Provide the old blockout, the new asset arrangement, the change register and matched views of the affected routes. Report actual traversal or camera tests separately from static render inspection. Include any device measurements with the scene, settings and workload, so an optimization claim can be reproduced.

The new Blender lab supplies only a static occlusion example. Its room, cameras and dummy are not a playable test map, and its full silhouette score does not certify clearance. That distinction should remain visible in the handoff so a future assistant does not cite the lab as evidence that a production map has passed.

## Efficient iteration

Recheck the affected routes after a change instead of repeatedly auditing unrelated areas. Broaden the review when the change reaches a shared component, global lighting setup or common collision rule. Keep a short record of failures and corrections so the next pass begins with evidence. This is a proposed workflow that reduces repeated uncertainty; no runtime validation or Claude capability evaluation occurred here.

Related: [Detail placement](14%20Detail%20placement%20should%20support%20the%20playable%20space.md), [Import pivots](04%20Import%20pivots%20are%20part%20of%20the%20model%20contract.md), [Player experience track](../../../07%20Game%20Design%20and%20Combat/Studio%20Mastery/Player%20Experience%20and%20Production/INDEX.md), [Engineering track](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/INDEX.md).
