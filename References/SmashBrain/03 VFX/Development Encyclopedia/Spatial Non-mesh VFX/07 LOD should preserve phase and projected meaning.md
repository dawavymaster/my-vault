---
title: "LOD should preserve phase and projected meaning"
date: 2026-10-17
tags: [vfx, non-mesh, lod, performance, research]
status: researched-proposal
implementation: false
---

# LOD should preserve phase and projected meaning

## Why distance alone is insufficient

The official [Camera API](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Camera.yaml) defines viewport projection and field of view. Its WorldToViewportPoint result describes a projected position and depth, not whether another object occludes that position. That is a useful boundary for an effect-quality system: projected size and visibility are related but different questions.

The policy below is an original untested proposal. It does not establish a Roblox particle budget or an automatic frame-rate guarantee. Its purpose is to prevent the quality system from destroying the same timing and shape decisions that made an effect readable in the first place. Current approved gameplay, UI, and locomotion remain unchanged.

A large ultimate far away may occupy more of the screen than a small spark beside the camera. A narrow beam viewed end-on may have a tiny projected length but still threaten the player. A source behind the camera may have a visible trail in front of it. These examples show why one distance threshold cannot adequately rank all layers. The system needs semantic importance plus a bounded estimate of visible footprint.

## Describe representations instead of scaling everything

Author a complete, reduced, and minimal representation for each important effect family. Complete adds texture detail, secondary motion, and decorative residue. Reduced preserves the source, travel direction, and contact while simplifying those accents. Minimal preserves the event's essential cue and timing. These are design descriptions; their eventual instance and texture budgets require measurement.

Do not multiply all rates, widths, sizes, and lifetimes by the same quality factor. Reducing width can make a beam look harmless, reducing lifetime can change the perceived active window, and reducing every particle count can leave only accidental holes. Instead, assign removal priorities. A brief source flash may be retained while ambient wisps are removed entirely. A contact ring may remain the same footprint while losing internal ornament.

Write down the invariant that each tier must preserve. For a projectile, that might be head location, direction, and arrival time. For a ground hazard, it might be the approved boundary and expiry. For a charge, it might be the transition from preparation to release. The visual tier should not change damage or control-denial behavior; those remain under gameplay authority and the G-only rule.

## Estimate projected relevance conservatively

For a compact effect, project a few representative points from its authored bounds rather than relying only on its center. Handle points behind the camera and near the projection boundary explicitly. A very large bound crossing the camera plane should not produce an infinite priority or a numerical error. Cap the estimate and use a sensible conservative category until the effect exits that condition.

Projected bounds are an estimate, not a pixel-accurate coverage measurement. Sparse particles may occupy little of a large bound, while a broad soft sprite may cover much more screen area than its bright center suggests. Use the estimate to choose candidates, then validate the policy with captures and profiling. Do not label an unmeasured bound calculation an exact GPU cost model.

Add semantic priority independently. The local player's incoming attack cue, a nearby opponent's contact, and a distant decorative storm have different stakes. Avoid a policy in which a huge cosmetic cloud consumes all resources and causes a small critical cue to disappear. Separate reserved critical capacity from best-effort decoration if the implementation architecture supports it.

## Hysteresis prevents quality flicker

Use different conditions for entering and leaving a tier, plus a minimum stable interval when appropriate. This avoids repeated switching as the camera hovers around a boundary. The intervals and thresholds are initial tuning values, not universal constants. Review a slow camera oscillation around every transition point; this intentionally exposes a problem that ordinary forward movement might miss.

Phase continuity is equally important. A tier change during a beam hold should not replay the launch flash. A reduced trail should not draw a bridge from a newly reused carrier to an old location. When two representations briefly overlap during transition, account for their combined brightness and cost. Crossfading everything can momentarily double the most expensive layers, so a transition may need staged replacement rather than a full overlap.

For short events, keeping the chosen tier for the event's lifetime can be preferable to mid-event switching. Sustained effects need more adaptive behavior. State the policy by event class. A universal “recalculate quality every frame” instruction encourages avoidable churn and makes artistic review difficult.

## Acceptance and failure evidence

The review matrix includes approach and retreat, field-of-view changes allowed by the game, camera orbit, sudden spectator relocation, overlapping effects, and an event ending during a tier change. Capture the exact transition time. The minimal version should still communicate the same event when its decorative layers are hidden.

Measure native frame cost on representative devices and encounters when implementation is authorized. A claim that an effect is optimized needs a workload, device, settings, and observed result. An offline projection experiment can validate arithmetic but cannot validate rendering performance. Record both evidence types without substituting one for the other.

## Claude prompt

Create a representation and transition policy for a Green Lantern charge, Cyclops beam, and Ghost Rider residue. For each, list semantic invariants, projected-footprint estimate, priority, tier content, hysteresis, and phase-preserving handoff. Predict a failure at a camera-plane crossing and a failure under simultaneous effects. Do not alter active gameplay windows, approved camera controls, or the protected UI. Reject any plan that simply scales all particle properties together or presents distance as a complete cost model. Implementation, device profiling, and visual acceptance are still pending.

## Related work

- [Late arrival reconstructs meaning before particles](05%20Late%20arrival%20reconstructs%20meaning%20before%20particles.md)
- [Transparency stacks need background and overlap trials](06%20Transparency%20stacks%20need%20background%20and%20overlap%20trials.md)
- [Weather sectors need handoffs and edge witnesses](09%20Weather%20sectors%20need%20handoffs%20and%20edge%20witnesses.md)
- [Cost measurement foundation](../../Non-mesh%20Production/Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md)
- [Accessibility and evidence](../../Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/07%20Design%20accessible%20impact%20and%20record%20quality%20evidence.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
