---
title: "Use time-based rhythm without smoothing away impact"
date: 2026-10-17
tags: [animation, r6, timing, anime, frame-rate, claude]
status: researched-guidance
implementation: false
---

# Use time-based rhythm without smoothing away impact

## Distinguish three clocks

Separate the authoring timeline, the runtime animation time, and the displayed frame cadence. A clip authored with 30 timeline frames per second can be displayed on a device drawing a different number of frames. Sampling a video at a few timestamps does not establish its continuous timing. Record seconds alongside frame numbers so that a two-frame accent does not silently change length when someone changes the timeline rate.

Roblox's Animation Editor documentation describes its default seconds:frames display and 30-frame timeline. Its AnimationTrack interface exposes playback speed, time position, and weight fading. These are mechanisms; they are not evidence that a particular SMASH clip runs correctly across devices. [Animation Editor](https://create.roblox.com/docs/animation/editor) and [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack/SetParameter).

## Anime timing is controlled contrast

A readable action can combine a stable preparation, a fast transition, a strong contact shape, and a purposeful recovery. The body should give the viewer something to recognize before demanding that they follow a rapid change. Holding every pose too long loses urgency; interpolating every interval with the same soft ease produces floating motion. The solution is a designed rhythm, not a universal command to animate more smoothly.

Write a beat sheet with preparation, commitment, contact, consequence, and recovery. Identify which beat carries information the audience must understand. A new attack direction may need a clearer preparation than the fourth strike in an already established barrage. A final pose that reveals the outcome may need more readability than a transitional pose. These durations must be evaluated against the actual game and reference; this document deliberately does not prescribe a universal frame formula.

The owner's request for punchy action and the complaint that some events happen too quickly are compatible. Preserve fast travel during the strike while giving its cause and result enough visual separation. A body can move decisively between recognizable shapes without shaking continuously. Effects should reinforce those shapes, not add unrelated peaks that compete with the attack's rhythm.

## Procedural timing must not depend on frame count

For a procedural action, evaluate pose from elapsed time or another declared animation clock rather than advancing a fixed amount every rendered frame. An expression such as progress = progress + 0.05 per frame changes duration with display rate. Compute a normalized phase from elapsed seconds and duration, then evaluate the intended curve. This is mathematical guidance, not a claim about any current project script.

A fixed interpolation fraction per frame also changes response with frame rate. Where exponential smoothing is actually appropriate, a common time-based fraction is `1 - exp(-lambda * dt)`, with lambda chosen for the desired response. This is not a replacement for authored contact timing, a reason to smooth a planted foot, or a solution to two systems fighting over a transform. Use the mechanism only after the motion's ownership and purpose are clear.

Keep gameplay and presentation clocks explicit when adding hit emphasis. A brief visual hold does not automatically authorize freezing a player, delaying the server's damage logic, or changing input responsiveness. In this project, G-only control denial remains binding. Test how the effect resumes: an accumulated time jump can skip recovery poses, while restarting from zero can repeat the impact.

## Diagnose boundaries, not only the middle

Capture action entry from idle, entry during approved movement, cancellation, normal exit, and immediate re-entry. The middle of a clip may be excellent while its boundary exposes a discontinuous pose or weight change. Compare the last outgoing pose to the first incoming pose at their actual weights. A long crossfade cannot always reconcile incompatible support states; it may create a period in which neither foot makes sense.

For loops, Roblox's editor documentation warns that it does not interpolate automatically from the final keys back to the first. Matching endpoint poses is a starting condition; also inspect movement direction and speed across the seam. [Looping guidance](https://create.roblox.com/docs/animation/editor). Do not add an unintended pause by duplicating a hold without considering the interval it creates.

**Prompt:** "Describe the rhythm in seconds, with frame equivalents only for the stated authoring rate. Preserve deliberate impacts. Test matched action times under different display cadences, inspect entry/exit/re-entry, and separate visual timing from gameplay authority. Report the first failing interval instead of applying global smoothing."

**Negative prompt:** "No frame-count-driven duration, no universal sine-wave motion, no smoothing every channel, no slow-motion substitute for readable blocking, no claim of frame-rate independence without a test, and no control denial outside the approved G behavior."

Related: [Mechanics index](INDEX.md) · [Ownership diagnosis](03%20Diagnose%20twitching%20by%20separating%20animation%20owners.md) · [Fighting footwork](05%20Fighting%20steps%20pivots%20and%20stops%20need%20contact%20intent.md) · [Repair benchmark](07%20A%20falsifiable%20R6%20animation%20repair%20benchmark.md)
