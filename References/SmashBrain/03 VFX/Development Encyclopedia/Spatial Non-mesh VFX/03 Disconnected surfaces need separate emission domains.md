---
title: "Disconnected surfaces need separate emission domains"
date: 2026-10-17
tags: [vfx, non-mesh, surfaces, topology, research]
status: researched-proposal
implementation: false
---

# Disconnected surfaces need separate emission domains

## Evidence and a bounded visual observation

The official [raycasting guide](https://create.roblox.com/docs/workspace/raycasting) explains hit position, normal, instance, and material, along with query filtering. A hit provides a local witness; it does not reveal an entire connected surface. This distinction matters when an effect crosses stairs, holes, two separate platforms, or a floor meeting a wall.

I inspected the saved still at `AdgzWAh_yw8/0190.000.jpg` during this research. It shows a bright circular particle ring over a grid, a selected ParticleEmitter beneath a Part, and visible Disc/Outward settings. This single frame supports a simple procedural ring demonstration. It does not show the ring conforming to steps, colliding with walls, or remaining stable during playback. The recipe below is original proposed work and has no native test evidence.

## Replace the bounding-box assumption

Suppose Poseidon's water surge reaches a broken walkway. A large emitter covering the whole area can place splashes in the missing gap, under the platform, or on the wrong elevation. The problem is topological: the intended receiving surface consists of multiple pieces. Increasing the emitter's rate cannot repair an incorrect birth region. The art specification needs an explicit answer for which pieces are eligible and how a visual transitions between them.

Create a set of receiving domains. Each domain records an identity, a surface witness, a local frame, an extent or sampled patch, and an expiry condition. The domain is a production data concept, not a new engine object. One domain may represent a flat landing; another represents the next stair; a third represents a wall contact. The effect can share timing and texture families while retaining separate orientation and support ownership.

Start with a deliberately small sampling scheme that is easy to inspect. Place candidate probes along the intended footprint and compare their hit heights and normals. Group results only when they plausibly belong to the same local patch. A dramatic normal change, missing hit, or unsupported distance should break the group. Do not draw a smooth interpolated bridge across a gap merely because neighboring samples hit something. Interpolation is a visual choice that needs a positive continuity assumption.

## Give seams an authored meaning

A seam can be hidden, emphasized, or treated as a break. Water may flow over an edge and become a detached falling ribbon. Dust may stop at the edge while a few free particles continue outward. A magical pulse may intentionally jump between islands with a brief connecting beam. These are different stories. Specify which story applies before selecting the carrier so that missing geometry does not accidentally become an unexplained visual teleport.

For the stair case, use a contact patch per visible tread only where the event actually reaches it. Let a separate traveling layer communicate the overall forward movement. This avoids asking one texture to be simultaneously flat on several elevations. Keep contact marks short enough that they do not extend through the riser. If a wall receives the same attack, rotate its contact layer to the wall's frame, while preserving the shared impact time and dominant direction of force.

Surface sampling also has artistic failure modes. Perfectly even puffs can look like dotted marching lights. Random offsets can leak across the edge that the probes were supposed to respect. Use variation within a validated region, and reduce it near uncertain boundaries. If a splash texture has a broad footprint, account for that footprint rather than validating only its center. The witness point alone is insufficient when the visible image extends several times beyond it.

## Missing and stale information

Classify a missing surface result. It may be an actual gap, a filtered object, a streamed-out region, or a late query after the source has disappeared. The visual system should not infer damage or movement from any of those cases. A conservative cosmetic fallback can omit the contact patch while retaining an approved source cue. If a critical gameplay boundary must remain visible, it needs an authoritative descriptor independent of opportunistic local contact decoration.

Store the domain's revision with its support reference. If the support is replaced, moved beyond the allowed relation, or no longer exists, retire that domain or rebuild from a fresh approved witness. Do not silently snap an old patch onto the nearest unrelated floor. That produces spatial discontinuity and can make an opponent misread where the action occurred.

## Test arrangement and acceptance

Build an isolated fixture containing two floor islands, a narrow gap, stairs, an angled ramp, a thin wall, and a moving platform. Run the same proposed water contact event across each arrangement. Record a top view for footprint correctness and a low side view for penetration. A front view alone can hide marks floating above the surface. Repeat after the source disappears and after the receiving object is removed.

For the reduced tier, keep fewer receiving domains with larger but carefully bounded contact shapes; do not simply stretch one patch across every surface. Favor the domains nearest the actual contact or most relevant to the local player. Preserve the timing and safe-space boundary even if decorative droplets disappear. The allocation should be stable enough that patches do not flicker between neighboring surfaces when the camera moves.

## Claude authoring prompt

Propose a Poseidon water-impact assembly for a broken walkway with stairs and a wall. Use particles, beams, or trails without an imported visible custom mesh. Define receiving domains, probe eligibility, grouping criteria, edge behavior, and missing-hit fallback. Explain how texture footprint affects boundary validation. Provide a reduced tier and an event-cancellation case. Do not let cosmetic raycasts become damage authority or add stun, knockdown, or control denial outside the protected G-only design. Reject a result that births particles across unsupported gaps, treats one normal as the whole surface, or claims the inspected ring still proves surface conformity. Native implementation and playback remain pending.

## Related work

- [Rotating supports require release-frame decisions](04%20Rotating%20supports%20require%20release-frame%20decisions.md)
- [Weather sectors need handoffs and edge witnesses](09%20Weather%20sectors%20need%20handoffs%20and%20edge%20witnesses.md)
- [Prove spatial claims with adversarial review views](12%20Prove%20spatial%20claims%20with%20adversarial%20review%20views.md)
- [Surface-frame foundation](../../Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/02%20Surface%20effects%20need%20contact%20frames%20and%20missing-hit%20policies.md)
- [Water and frost recipe](../../Non-mesh%20Production/Expansion%2002/Design%20Recipes/01%20Water%20momentum%20and%20frost%20deposition.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)
- [Inspected ring still, sampled at 190 seconds](../../Non-mesh%20Production/References/Frames/AdgzWAh_yw8/0190.000.jpg)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
