---
title: "Weather sectors need handoffs and edge witnesses"
date: 2026-10-17
tags: [vfx, non-mesh, weather, locality, research]
status: researched-proposal
implementation: false
---

# Weather sectors need handoffs and edge witnesses

## Two creator approaches and their limits

In [Rain Module + Plugin](https://devforum.roblox.com/t/rain-module-plugin/157190), buildthomas describes particles and moving attachments, camera-relative presentation, and outdoor occlusion, with explicit quality and density tradeoffs. In the newer [Optimized Raycast Rain Module](https://devforum.roblox.com/t/optimized-raycast-rain-module/4835340), tommc1337 describes beam streaks, mist, and splash layers, acknowledges fast-camera gaps and angled roof leakage, and explains that offset splash populations can cross walls. These are creator implementation reports; neither is a benchmark for this game. No module was downloaded or installed.

The original proposal below extends the earlier weather recipe into sector ownership and transitions. It is intended for an arena's atmosphere, not a new weather gameplay mechanic. Rain, ash, dust, and falling magical fragments can share scheduling concepts, but their visual grammar and exposure rules should remain distinct.

## Separate coverage from exposure

Coverage answers where the local observer needs visible weather. Exposure answers where that weather is allowed to appear. A camera-centered region can solve coverage while still placing rain under a roof. A correct roof test can solve exposure at one point while leaving a visible empty band when the camera moves quickly. These are different systems and should have separate diagnostic views.

Define a small set of local sectors around the observer with a stable world relationship. Each sector has an identity, presentation state, exposure evidence, and a generation number. The sector arrangement is an application proposal, not an engine weather feature. The arrangement should avoid obvious repeated boundaries in the ordinary camera range. If a grid is used for scheduling, the visible texture distribution should not simply reveal that grid as empty lines.

When the observer moves, prepare incoming sectors before retiring outgoing ones when budget allows. Use a bounded overlap zone rather than instantly moving every visible layer. The overlap must not double the apparent rain density. A proposed weighted handoff can keep the combined contribution near the intended amount while each side changes responsibility. Verify the visual result; a mathematically neat weight does not guarantee that two different stochastic populations look continuous.

## Roof edges need more than one vertical sample

A slanted rain direction can pass under an overhang even when the point directly above the receiver is covered. The relevant exposure witness follows the intended incoming direction, not automatically world up. At a roof edge, consider the visible footprint of the streak and splash layers. A single valid center point does not validate a broad texture extending beyond that point.

Choose a conservative edge policy. Near uncertain boundaries, reduce splash spread, shorten the local visible streak, or omit decoration. Do not increase ray lengths or probe counts without a reasoned failure case. Sampling more of the wrong direction is still wrong. Record the expected behavior for thin roofs, open windows, doorways, and angled incoming weather before tuning.

Moving blockers need invalidation. A door opening should eventually expose weather behind it; a door closing should stop new inappropriate birth. Existing detached particles may need a short fade policy rather than a hard global clear. The delay and fade are artistic and performance tradeoffs, so label them as initial test choices. Avoid claiming perfect occlusion for every geometry configuration.

## Keep ambient motion from becoming combat noise

Weather texture scale should support the arena's depth without competing with attack speed lines. For a Thor-heavy encounter, bright downward rain streaks and lightning accents can merge into a confusing field. Reserve stronger contrast and directional punctuation for active combat. The weather manager should be able to reduce nonessential density during a crowded encounter without altering the approved attack cues.

Local weather changes should not mutate global wind or lighting independently for each cast. Shared environment state needs an owner. A hero effect may have its own local directional accents while the arena weather retains its established direction. If a cinematic intentionally changes atmosphere, the transition and restoration belong to the cinematic/environment coordination design, not to a stray emitter's cleanup callback.

Audio evidence must be kept separate. A rain system may advertise dynamic sound, but this research did not listen to its examples. Future review should compare sound transitions at doorways with visual exposure transitions. It is possible for the rain image to stop correctly while the audio still implies that the listener is outside; that mismatch weakens spatial credibility.

## Test the handoff rather than only the stationary view

Use a slow walk, a fast dash permitted by the current game, a sudden spectator-camera relocation, and a camera turn while standing still. Pass under a thin roof, beside a wall, through a doorway, and across a high ledge. Inspect both the nearby streaks and the distant continuity. A beautiful stationary screenshot cannot certify coverage during movement.

Add a debug view that colors sector ownership and marks exposure witness points. This makes a visible gap traceable to missing coverage, stale exposure, or an overly aggressive quality decision. Keep that diagnostic layer separate from production visuals. Repeat with one sector intentionally delayed so the fallback can be assessed rather than assumed.

## Claude prompt

Propose a local non-mesh rain system for a combat arena using separate coverage and exposure policies. Define sector identity, preparation, handoff weights, stale-data handling, roof-edge conservatism, and combat-density priority. Name what is taken from creator reports and what remains original design. Provide a fast-camera and angled-overhang test. Preserve approved locomotion, UI, and G-only gameplay restrictions. Reject a plan that calls camera-relative weather world-wide simulation, guarantees perfect roof occlusion, or treats a published performance claim as this project's measured result.

## Related work

- [Disconnected surfaces need separate emission domains](03%20Disconnected%20surfaces%20need%20separate%20emission%20domains.md)
- [Transparency stacks need background and overlap trials](06%20Transparency%20stacks%20need%20background%20and%20overlap%20trials.md)
- [LOD should preserve phase and projected meaning](07%20LOD%20should%20preserve%20phase%20and%20projected%20meaning.md)
- [Weather recipe foundation](../../Non-mesh%20Production/Expansion%2002/Design%20Recipes/06%20Weather%20layers%20that%20respect%20the%20arena.md)
- [Streamed-target readiness](../../Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/04%20Prepare%20assets%20and%20streamed%20targets%20before%20the%20effect%20deadline.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
