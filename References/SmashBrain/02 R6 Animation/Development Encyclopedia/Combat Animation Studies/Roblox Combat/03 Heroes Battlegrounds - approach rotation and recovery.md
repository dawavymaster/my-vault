---
title: "Heroes Battlegrounds: approach, rotation, and recovery"
date: 2026-10-17
tags: [animation, r6, combat, visual-study, sampled-reference]
status: sampled-visual-study
implementation: false
---

# Heroes Battlegrounds: approach, rotation, and recovery

## Source and evidence boundary

[Heroes Battlegrounds — MASTERY BAKUGO and IIDA REWORK](https://www.youtube.com/watch?v=dN_3hJdGB5o), published 2026-08-29 on the game's channel, is a 1080p60 update showcase. Review: 22 broad samples, 250 ms samples at 0–4 seconds, 500 ms samples at 96–106, and 50 ms samples at 99.4–100.4. Later cosmetics/emotes are not additional combat studies. No continuous playback or audio review.

[Local reference](Media/dN_3hJdGB5o/reference.mp4) · [M1 samples](Frames/dN_3hJdGB5o/m1-sequence.jpg) · [Iida samples](Frames/dN_3hJdGB5o/iida-sequence.jpg) · [Turbine detail](Frames/dN_3hJdGB5o/turbine-detail.jpg)

## Observed staging in the sampled windows

Opening M1 samples alternate body lean and orange arm-region accents; a burst appears at 1.75 seconds, followed by an upright figure around 2.25–2.5.

In Turbine Drive, the actor approaches the dummy at 99.4–99.65 with light near the legs. At 99.7–99.9, the body is lower and rotated near the target. White/cyan circular effects become dominant at 99.95–100.10. The actor is more upright at 100.15–100.20; by 100.30–100.40, the strongest ring has cleared and the attacker is separated from the target. The camera, small dark legs, and effects prevent reliable sole-contact judgments.

![Turbine Drive sampled every 50 ms](Frames/dN_3hJdGB5o/turbine-detail.jpg)

The samples support these pose and coverage observations, not the backend move logic, exact hit count, joint type, network behavior, or every-frame continuity.

## Production inference: build a move as spatial phases

A useful proposed structure is approach, redirection, accent, and recovery. These are animation design phases, not claims about the game's code. Each phase should answer a different question: where is the attacker going, how does the body redirect force, what confirms the event, and where can the actor go afterward?

For an original SMASH Universe action, sketch those phases in a top-down path diagram and a side-view pose strip. The top-down diagram reveals whether an apparent spin is an in-place rotation, a curved travel path, or both. The side view reveals whether a low torso is supported by the intended leg configuration or merely intersects the floor. Avoid using camera rotation to compensate for an unclear world-space path.

For classic R6, a low rotational action needs deliberate whole-limb arrangements. There is no automatic knee solution hidden inside the standard six-part silhouette. Decide which leg is extended, which leg is closest to support, and how the torso keeps the action readable. If a pose requires anatomical articulation that the actual rig lacks, redesign the silhouette or explicitly use an authorized different rig; do not pretend the limitation disappeared.

## Separate travel direction from pose rotation

AI-authored movement often becomes twitchy when direction selection and pose rotation continually overwrite one another. The research implication is to specify a stable coordinate frame for the move. State whether the intended forward direction is captured when the action begins or updated under a documented steering rule. State which system owns actual character travel and which system produces cosmetic lean.

A proposal can allow steering without chasing a new look direction every render frame. For example, define a constrained turn interval and a later committed strike interval. The exact allowed angles and times must come from gameplay requirements and testing, not this video. The important principle is that a moving input target should not repeatedly reset the animation's reference frame.

Likewise, a turning leg should not be interpreted as a new root destination. Keep root travel, torso orientation, and limb pose as separate authored intentions until the runtime composition is designed. When the preview is clean but gameplay jitters, inspect competing writers and blend ownership before adding smoothing. Smoothing a conflict can reduce the symptom while preserving wrong contacts.

## Proposed dense review protocol

Render an effects-off version from a fixed three-quarter camera. Add a floor grid, a root path trace, and a marker for the declared support region. Sample the approach, rotation maximum, reversal, and recovery at a spacing appropriate to the export frame rate. Inspect the actual intervening frames when a reversal appears; a 50 ms study like this one skips two frames between samples in a 60 fps source.

Then view the complete action in real time. Frame inspection can find a bad pose, but it cannot certify the perceived rhythm or absence of flicker. Record playback separately from sampling. Add the effects only after the naked motion passes the intended contact and silhouette checks. Repeat from the real gameplay camera, since an action designed for a close showcase can become unreadable at a distant arena view.

Inspect cancellation too. Stop the proposed action before contact, during its strongest rotation, and after the visual accent. The character must return through an intentional transition without a root jump or a lingering procedural offset. No cancellation behavior was observed or tested in the source video; this is a required production check for a future implementation.

## Claude production brief

Use the source as a spatial and readability reference. Do not copy its opponent displacement into ordinary attacks: SMASH Universe reserves stun, knockdown, anchoring, dragging, input freezing, and other control denial for G. Preserve the approved locomotion and Theme089/Inked Steel UI.

Before building, deliver an annotated four-phase board, the true rig contract, movement ownership, a support/contact ledger, and an effects-off review plan. Explain which visible features motivate the design and which choices are original. Provide a fallback pose if the requested low spin cannot be made coherent on the current R6 rig.

Reject a spinning root used only to hide awkward feet. Reject a burst that begins before the action direction is readable. Reject a recovery that snaps to idle while the movement controller still carries the actor forward. Reject claims of zero bugs, perfect contacts, or successful replication without the corresponding evidence. The finished reference is a quality target; reliable production comes from these explicit checks and subsequent implementation testing.

## Related

- [01 Janxt - staged counters and a rigid-limb kick.md](01%20Janxt%20-%20staged%20counters%20and%20a%20rigid-limb%20kick.md)
- [02 Tze - early Jujutsu Shenanigans impact readability.md](02%20Tze%20-%20early%20Jujutsu%20Shenanigans%20impact%20readability.md)
- [Animation interruption transitions](../../Animation%20Research/12%20Test%20interruptions%20as%20animation%20state%20transitions.md)
- [Three-observer replication](../../Animation%20Research/03%20Prove%20animation%20replication%20with%20three%20observers.md)
- [Procedural motion composition](../../Animation%20Research/02%20Compose%20procedural%20motion%20without%20accumulating%20stale%20poses.md)
- [Time-based rhythm](../../../R6%20Production/Mechanics/06%20Use%20time-based%20rhythm%20without%20smoothing%20away%20impact.md)
- [Reference-first acceptance](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
