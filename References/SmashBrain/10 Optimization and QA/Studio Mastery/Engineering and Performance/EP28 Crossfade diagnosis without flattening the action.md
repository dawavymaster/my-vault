---
title: "Crossfade diagnosis without flattening the action"
date: 2026-10-25
tags: [smashbrain, engineering, r6, animation-blending, twitch]
review_state: primary-source-reading-and-original-synthesis
runtime_tested: false
---

# Crossfade diagnosis without flattening the action

## Evidence and distinct failure

Two valid clips look good separately but produce an odd foot shuffle at their transition. AnimationPriority is evaluated per joint; same-priority tracks blend according to their weights, and lower-priority contribution depends on remaining weight. AnimationTrack describes current/target weight and fade duration. Sources: [AnimationPriority](https://create.roblox.com/docs/reference/engine/enums/AnimationPriority), [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack), selected API bodies read 2026-10-25. This is a different diagnosis from two scripts directly overwriting a joint transform.

## Original blend review

Inventory the tracks that affect the troublesome joints during the transition. Record priority, current weight, target weight, fade interval, source phase and activation ownership. Do not infer the blend from clip names or target weights alone. A requested target may not yet have been reached, and different joints can receive different effective contributions.

A long crossfade can soften a deliberate pose accent. A very short one can expose a discontinuity between incompatible poses. Neither “always smooth more” nor “make every fade zero” is a professional rule. The right transition depends on the support state, direction of motion, silhouette and timing of the outgoing and incoming actions.

For an R6 punch, compare the pelvis/root relationship, planted-leg proxy, arm silhouette and recovery direction through the blend window. If the outgoing stance has one leg forward and the incoming clip assumes the opposite support, averaging can produce an unintended shuffle even when each source clip is sensible. The repair may be a better transition pose or phase alignment, rather than reducing every frame's animation intensity.

## Controlled diagnosis sequence

Preserve the accepted clips and capture the transition as it currently behaves in a later authorized disposable scene. First inspect the incoming clip in its intended isolated state. Then compare the transition with the actual outgoing state. Finally vary only the suspected fade or track ownership condition. Keep the camera and playback schedule unchanged so apparent improvement is not caused by hiding the legs.

If the isolated incoming clip twitches, blend tuning is not the first repair. If both clips are clean but the overlap shuffles, inspect their support compatibility and weights. If a third obsolete track remains active, resolve its lifecycle rather than compensating by assigning enormous weights. Raising every track to the highest priority can conceal symptoms while breaking legitimate layering elsewhere.

The same [AnimationTrack reference](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) distinguishes Stopped from Ended: playback can stop while fade-out influence remains. Choose the lifecycle signal that matches the operation. That does not mean every incoming clip must wait until Ended; an intentional crossfade needs overlap. It means cleanup and claims of “no remaining influence” must use the appropriate evidence.

The source API warns about some immediate-stop behavior for Motor6Ds with zero MaxVelocity. That does not establish the current SMASH rig state. Source: [AnimationTrack.Stop](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack#Stop), reviewed 2026-10-25. Treat a zero-fade recipe from a forum as a hypothesis requiring the actual rig and transition evidence, not a universal fix.

## Preserve authored intent

Write the intended transition outcome before tuning: maintain a particular support leg, retain the punch's fast extension, let the torso unwind, then recover to the approved locomotion state. A candidate that removes twitch by making the whole action slow and evenly eased fails that intent. The owner specifically wants strong whole-body coil, overlap and elastic action; engineering should preserve those decisions.

Keep approved BZ1 Movement Pack 322 and flying locomotion untouched. A move's temporary transition does not authorize replacing the locomotion package, adding an unsupported body rig or changing gameplay recovery. The goal is a compatible handoff around the current accepted system.

## Acceptance and prompt

Acceptance requires the intended support and silhouette through the full blend, no stale track contribution, preserved accents, and correct return to the approved state. Inspect normal-speed motion and targeted frames; a low numerical pose difference is not enough to establish weight or appeal. No engine blend or animation footage was executed or viewed in this session.

“Identify per-joint contributing tracks and actual weights across the transition. Separate clip defects, incompatible support poses and stale lifecycle contributions. Tune the smallest demonstrated cause, preserve fast accents and whole-body motion, and do not solve twitch by flattening the animation or replacing approved locomotion.”

Related: [Competing writer diagnosis](EP03%20R6%20twitch%20from%20competing%20pose%20writers.md), [Track lifetime](EP04%20Replicated%20animation%20and%20local%20pose%20correction.md), [Support-space witness](EP26%20R6%20support%20contact%20in%20the%20moving%20surface%20frame.md), [Index](INDEX.md)
