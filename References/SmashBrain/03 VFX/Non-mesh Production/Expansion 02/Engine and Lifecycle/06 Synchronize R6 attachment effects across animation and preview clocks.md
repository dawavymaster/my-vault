---
title: "Synchronize R6 attachment effects across animation and preview clocks"
date: 2026-10-16
tags: [vfx, non-mesh, r6, animation-markers, attachments, synchronization]
status: researched-production-guidance
implementation: false
---

# Synchronize R6 attachment effects across animation and preview clocks

## Evidence and the actual problem

An effect can look twitchy because its source jumps, because its birth event repeats, because its texture pivot moves, or because two clocks disagree. Those failures need different repairs. This note proposes a synchronization contract for rigid R6 animation and non-mesh effects. It does not animate a live character, upload an animation, test marker delivery, or modify approved locomotion. Its examples describe a future preview and integration harness, not an already functioning system.

Roblox's [AnimationTrack source documentation](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/AnimationTrack.yaml) defines TimePosition in seconds, requires a playing track when setting it, and supports pausing playback through zero speed. GetMarkerReachedSignal identifies a named KeyframeMarker rather than a keyframe name. Stopped and Ended have different fade-completion meanings. These API distinctions are relevant to controlled previews; they do not authorize freezing a player's movement or adding control denial to ordinary attacks.

## Declare the clocks before aligning events

List the source animation's frame rate and frame origin, exported duration, imported track duration, gameplay phase time, effect-local time, and capture time. A frame label such as twelve is incomplete without its rate and start convention. Converting a source frame to elapsed time requires subtracting the chosen starting frame before dividing by frames per second. An off-by-one convention error can move a short impact accent visibly even when the overall clip duration looks correct.

Do not compare a Blender timeline frame directly to a Roblox render-frame counter. The animation is evaluated over time, while the display samples that result at the client's rendering cadence. A frame drop may omit the single screenshot where an accent was strongest without proving the event failed to occur. Conversely, a burst that lasts one callback can become inconsistent if its duration is implicitly tied to rendering. Define presentation windows in time, then review how they sample at the supported frame rates.

For each semantic event, name the authority. A hand glow may follow an authored charge marker. A confirmed impact must correspond to approved gameplay contact. A recovery fade may follow the move's presentation state. The animation marker is not automatically an authoritative damage signal merely because it is convenient. If the existing game already controls these phases, integrate with that contract instead of creating a second independent scheduler that happens to use similar timestamps.

## Calibrate an R6 source frame honestly

Classic R6 arms are rigid segments; they do not contain the articulated wrist, elbow, and separate hand assumptions common in R15 or human skeleton tutorials. Define a hand-like effect origin as a measured local attachment offset on the actual R6 arm or approved weapon. The official [Attachment source documentation](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Attachment.yaml) describes local CFrame offsets and the derived world transform. This gives a real attachment mechanism without inventing joints.

Calibrate that offset in neutral, anticipation, contact, and recovery poses. A location that looks correct with the arm down can sit inside the torso when the shoulder rotates across the body. Draw or inspect the attachment's orientation as well as its position. A beam needs a deliberate axis, a muzzle effect needs a forward direction, and a palm glow may need a different frame from a weapon grip. Do not fix every issue by rotating the whole arm; preserve the approved pose and correct the effect frame when the frame is the actual problem.

Separate source-following layers from detached layers. A charge glow can remain arm-relative until release. A released projectile or smoke residue should not keep following the arm merely because it was born there. Record the handoff: which transform is sampled, when it is sampled, what spatial data is retained, and which layer stops following. The existing particle carrier contract handles the motion mechanics; the new requirement here is that the handoff is synchronized with the intended animation phase.

## Export agreement is more than matching duration

Compare the source and imported poses at selected semantic times and between them. Equal start and end times do not establish that shoulder rotation, root motion, and attachment trajectory agree throughout the attack. A retiming change can preserve endpoints while shifting the source of an effect away from its planned contact. Record the animation asset version and attachment calibration version together so that a revised animation cannot silently reuse obsolete offsets and timing assumptions.

Use a simple diagnostic emitter or visible witness before the finished effect. A small marker at the attachment makes trajectory errors easier to see than a large aura. Review the clean pose, witness path, single accent, and complete effect in that order. If the witness is smooth but the finished effect twitches, inspect texture pivots, history, and repeated births. If the witness itself jumps, inspect animation ownership, exported curves, and transform composition before adjusting particle settings.

Avoid untested claims about seeking across markers. A preview that jumps TimePosition directly to the impact pose cannot be assumed to reconstruct every missed particle or reproduce continuous trail history. Define preview modes explicitly: pose inspection, continuous playback from a clean start, and optional event reconstruction. Event reconstruction is a custom policy requiring its own implementation; it is not an automatic consequence of the engine exposing a seekable animation time.

## Make repeated previews and cancellation trustworthy

Each preview run should acquire a fresh presentation identity, establish the starting pose and source frame, clear previous visual history where appropriate, and connect its listeners once. Reusing the same preview button must not accumulate marker connections. A repeated marker name in a looping action needs a deliberate per-loop or per-phase policy. Do not treat all repeats as bugs, but do not let an unintended loop create another opening explosion indefinitely.

Scrubbing backward should not leave future particles visible unless the preview explicitly supports that reconstructed state. Stopping a track may still involve a fade, so effect cleanup must follow its own declared semantics rather than assuming one event means every visible layer is gone. A canceled combat action must reject later marker callbacks. These rules apply to preview ownership without authorizing changes to gameplay stun, knockdown, input, or character anchoring; the G-only control-denial rule remains intact.

Changing playback speed needs a documented relationship between animation and effect timing. Some layers should compress with the animation; others may retain a physically readable decay after the contact. A fixed wall-clock delay scheduled at startup will not automatically follow a later speed change. Test the intended policy at normal speed, a deliberately slower review speed, and an interrupted transition. Label review speed as a diagnostic condition, not the shipped timing, and do not use slow-motion footage alone to certify normal-speed appeal.

## Claude acceptance packet

Require a timing ledger with source frame, elapsed animation time, semantic event, authority, attachment, effect phase, and observed capture time. Ask Claude to explain every mismatch before adding more keys or brighter VFX. Reject fabricated R6 wrists, duplicated animation writers, marker connections created every frame, and seek previews reported as continuous playback tests. The final evidence should include the clean animation and final presentation from the same camera, plus a second view that exposes depth and support contacts. This note provides the plan; all engine outcomes remain untested.

## Related

- [Classic R6 constraints](../../../../02%20R6%20Animation/R6%20Production/Mechanics/01%20Classic%20R6%20is%20a%20rigid%20silhouette%20system.md) prevents invented joints.
- [Competing animation owners](../../../../02%20R6%20Animation/R6%20Production/Mechanics/03%20Diagnose%20twitching%20by%20separating%20animation%20owners.md) diagnoses source motion.
- [Blender export continuity](../../../../02%20R6%20Animation/R6%20Production/Mechanics/04%20Preserve%20rotation%20and%20contact%20across%20Blender%20export.md) checks the imported path.
- [Existing particle carrier contract](../../Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) defines follow versus detach.
- [Texture alpha and pivots](01%20Texture%20alpha%20is%20a%20production%20contract%20not%20a%20glow%20fix.md) isolates image-based apparent jitter.
- [Surface witnesses](02%20Surface%20effects%20need%20contact%20frames%20and%20missing-hit%20policies.md) links markers to actual support intent.
- [Approved effect intent](05%20Replicate%20approved%20effect%20intent%20without%20trusting%20cosmetic%20claims.md) separates marker presentation from gameplay authority.
- [Asset deadlines](04%20Prepare%20assets%20and%20streamed%20targets%20before%20the%20effect%20deadline.md) prevents readiness from shifting contact timing.
