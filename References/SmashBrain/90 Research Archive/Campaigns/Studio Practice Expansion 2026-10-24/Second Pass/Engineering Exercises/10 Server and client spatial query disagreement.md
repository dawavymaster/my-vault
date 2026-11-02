---
title: "Server and client spatial query disagreement"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "spatial-queries"]
status: research-study
implementation_tested: false
---

# Server and client spatial query disagreement

## Production failure

The local camera sees an unobstructed punch path, but the server rejects the contact because a barrier exists in authoritative geometry. Another client has the barrier and sees a different story. A developer “fixes” the problem by trusting the client's miss or hit result, turning a presentation disagreement into a combat exploit. The actual issue may be incomplete geometry, different query filters, or a mismatched query time.

This exercise makes spatial disagreement diagnosable. It is not a proposal to change the project's current streaming mode, map hierarchy, or combat authority. First compare the active implementation with its intended contract and reproduce the discrepancy in an isolated fixture.

## Source evidence

[Roblox's streaming documentation](https://create.roblox.com/docs/workspace/streaming) describes partial client scene availability. The [WorldRoot query reference](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) distinguishes bounding-box overlap queries from actual occupied geometry. These are two separate reasons apparently similar queries can disagree. The diagnostic protocol and presentation policy below are original SMASH adaptation.

## Original SMASH adaptation

Capture a query receipt, not just a Boolean result. Include action identity, actor generation, query kind, shape dimensions, origin and direction in a named coordinate frame, authoritative time or step, filter revision, collision policy, and candidate identities. A raw world position without the scene revision does not explain what geometry was available when it was evaluated.

Classify disagreements before proposing a fix. Availability mismatch means a client lacks an object. Filter mismatch means both sides possess it but apply different rules. Temporal mismatch means they query different poses. Shape mismatch means one uses a ray and another a swept volume. Identity mismatch means they compare different actor generations. These categories require different remedies and should not be collapsed into “lag.”

The mechanical result remains governed by the intended authoritative combat contract. Local prediction may provide a reversible anticipation or provisional effect, but must not make permanent claims about damage, resource awards, or another player's state. When correction occurs, choose a presentation that communicates uncertainty without repeatedly snapping the actor or obscuring important counterplay.

## Concrete exercise

Build a fixture with one attacker, one target, and one thin barrier. Run two simulated observers: one has the full geometry set; the other intentionally omits the barrier in its query model. Keep the same origin, shape, and filters. This demonstrates availability disagreement separately from network timing. Then restore the barrier and deliberately change one filter to demonstrate the second category.

Repeat with a long decorative mesh whose bounding box overlaps the attack but whose occupied geometry does not. If a broadphase overlap returns it, the code must treat it as a candidate rather than proof of contact. Add a narrowphase or explicit shape policy appropriate to the gameplay. Do not switch query methods until their costs and semantics fit the actual contact definition.

Finally, move the target between two recorded time samples while keeping scene availability constant. The resulting discrepancy should be labeled temporal. A diagnostic tool that attributes every disagreement to missing assets has failed this exercise even if it correctly diagnoses the first trial.

## What to show the reviewer

Render the two query shapes and their result categories in an isolated diagnostic view. Label world-space coordinates and the sample step. Use different symbols as well as colors so the result is readable without relying on hue. Display a short explanation such as “barrier absent from client sample” instead of a misleading green “hit” label.

Keep these debug shapes out of normal gameplay and exclude them from subsequent queries. Otherwise the diagnostic tool changes the phenomenon it measures. Logs should identify the filter version and scene generation without serializing the whole map on every attack.

For cutscene contact, inspect the visible pose separately. A server-confirmed contact can still look unconvincing if the fist misses in the camera view. Solve that through authored staging, valid pose alignment, and timing; do not secretly expand the hitbox until poor animation appears to connect.

## Acceptance and Claude task prompt

A pass correctly classifies all three controlled disagreement sources, preserves authority, and distinguishes broadphase candidates from confirmed contact. Fresh valid attacks must still work. Include a negative control in which both observers use identical inputs and agree, so a diagnostic system cannot pass by flagging every attack.

“Reproduce one client/server contact disagreement using a complete query receipt. Separate availability, filtering, shape, identity, and time. Build three controlled fixtures and explain the required presentation correction. Preserve current streaming and locomotion settings; do not replace authoritative results with client claims or enlarge hitboxes to conceal weak posing.”

Related: [Readiness ledger](09%20Per-participant%20asset%20readiness%20outcome%20ledgers.md) · [Projectile sweeps](11%20Projectile%20sweeps%20at%20initial%20overlap%20and%20rotation.md) · [Index](INDEX.md).
