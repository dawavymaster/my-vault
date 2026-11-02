---
title: "Rotating supports require release-frame decisions"
date: 2026-10-17
tags: [vfx, non-mesh, motion, supports, research]
status: researched-proposal
implementation: false
---

# Rotating supports require release-frame decisions

## Evidence boundary

The official [BasePart API](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/BasePart.yaml) distinguishes assembly center-of-mass linear velocity from velocity at another position and documents `GetVelocityAtPosition`. This is relevant to a rotating support: a point near its edge can move differently from its center. It does not guarantee that every scripted transform animation produces the velocity data an effect author expects.

This note extends the earlier contact-frame guidance to rotating supports, release events, and changes of ownership. All procedures are original proposals. No physics or particle behavior was tested. Examples use a decorative spark effect on a rotating platform or a Green Lantern construct presentation; they do not authorize new movement mechanics, a new roster entry, or any live-game change.

## Decide what remains attached

Separate the source, the visible residue, and the released particles. A glowing seam drawn on a platform should remain in that platform's local frame. A spark that leaves the seam may inherit some launch motion and then exist in world space. A smoke trail may remain behind the moving platform. If all three share one parent-motion rule, the residue can slide incorrectly or the released particles can orbit with the support long after they should have detached.

Write a release contract for each layer. It includes the support identity and revision, local source pose, birth time, release time if any, and the rule for motion after release. The contract should also state what happens when the support is removed. A short flash might be discarded; a detached spark may finish its lifetime; an essential contact cue may fall back to its last validated world position for a bounded interval. None of these should be left to accidental ancestry behavior.

Rotation creates a specific visual test. Place the same source at the center and at the rim of a rotating disk. The center version should not be assumed to validate the rim version. Compare the direction of released accents to the instantaneous path tangent of the source. If sparks appear to launch straight from the center regardless of source position, the motion inheritance is missing an important part of the intended motion. If they inherit too much and fly sideways beyond the readable envelope, reduce the artistic inheritance deliberately.

## Separate physical data from an authored transform path

For a physically simulated support, inspect available point velocity as data. For an authored transform path, the visual system may instead need a derivative of that path or finite differences of the actual source position. Those alternatives should be explicit modes, not silently mixed. A finite difference divides displacement by elapsed time; it becomes unstable when elapsed time is tiny and misleading across teleports. Reject or clamp discontinuities according to an authored cosmetic policy rather than treating them as enormous launch velocity.

An angular-motion estimate likewise needs continuity. If an orientation representation changes sign while describing the same rotation, a naive difference can suggest a huge spin. Prefer a well-defined transform-delta approach in implementation and review it with a fixed test path. This note does not supply untested quaternion code. The acceptance requirement is simpler: a smoothly rotating source must not produce isolated direction spikes or speed spikes in its visual release data.

Be careful with a support that itself moves while the character performs an attack. The character's local hand motion, root motion, and platform motion are distinct contributors. Choose the intended coordinate composition and test with one contributor enabled at a time. Do not repair the result by changing approved locomotion. A cosmetic attachment or launch frame can be corrected independently of the character controller.

## Handoffs and pooled carriers

When a source transfers from one support to another, terminate the old attachment relationship at a defined event. Do not let the next update select whichever support happens to be nearest. The old residue can remain with its old support while the new source begins on the new one. A shared visual identity can connect them, but their transform owners are different.

Pooling introduces another hazard: a carrier reused for a new event can drag old particles or trail history into the new location. The lifecycle must settle old visual residue before reuse, or use a fresh carrier for the new phase. Keep the event generation number with every delayed action so a cleanup from the old use cannot disable the new effect. This is especially visible when two players trigger the same template close together.

## Required diagnostic sequence

Review five motions: static support; constant translation; constant rotation; combined translation and rotation; and a deliberate teleport discontinuity. Add two placements, center and rim, and two source behaviors, attached glow and detached spark. That small matrix isolates many errors which are hidden by a single attractive spinning preview. Record source trajectories and visible particles separately so the review can distinguish incorrect input data from an unsuitable carrier setting.

Repeat with support removal, character removal, and event cancellation. The expected result should be stated before playback. A faint residue continuing to expire may be correct; a permanent source continuing to emit is not. Low-detail mode should simplify released accents while preserving the attachment point and release instant. It should not switch coordinate systems just because the quality setting changed.

## Claude authoring prompt

Specify a non-mesh spark-and-glow effect on a rotating support. Give each layer a transform owner, release rule, data source for velocity, discontinuity policy, and cleanup owner. Compare center and rim placements. Include a scripted-transform case and explain why its apparent motion cannot be assumed to equal physical assembly velocity. Provide a pooled-reuse rejection test. Do not modify the live controller, approved locomotion, Theme089/Inked Steel, or G-only control-denial behavior. Label all numerical limits as initial test values until measured. Reject a prototype whose released particles follow an old support indefinitely or whose support handoff draws a visible bridge across unrelated locations.

## Related work

- [Disconnected surfaces need separate emission domains](03%20Disconnected%20surfaces%20need%20separate%20emission%20domains.md)
- [Curved projectiles need a stable visual frame](08%20Curved%20projectiles%20need%20a%20stable%20visual%20frame.md)
- [Curved ribbons expose sampling and twist errors](11%20Curved%20ribbons%20expose%20sampling%20and%20twist%20errors.md)
- [Birth versus carrier motion](../../Non-mesh%20Production/Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md)
- [R6 attachment clock coordination](../../Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/06%20Synchronize%20R6%20attachment%20effects%20across%20animation%20and%20preview%20clocks.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
