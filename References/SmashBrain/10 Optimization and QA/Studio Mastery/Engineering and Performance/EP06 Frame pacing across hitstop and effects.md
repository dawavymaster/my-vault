---
title: "Frame pacing across hitstop and effects"
date: 2026-10-25
tags: [smashbrain, research, engineering, frame-pacing, timing]
review_state: original-synthesis-primary-docs
runtime_tested: false
---

# Frame pacing across hitstop and effects

## Production question and evidence

A move feels punchy on the creator's desktop and sluggish on a phone. Average FPS cannot explain whether a few long frames interrupted contact, camera recoil or input recovery. Roblox's MicroProfiler documentation emphasizes consistent frame times and inspection of individual spikes. The design guide recommends a real baseline device and warns that Studio's device emulator is not an accurate memory measurement. Sources: [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) and [Design for performance](https://create.roblox.com/docs/performance-optimization/design), Roblox Creator Hub, accessed 2026-10-25.

## Original SMASH adaptation

Treat timing as several contracts rather than one universal delta. Combat authority decides when an action is allowed to affect state. Animation playback presents the pose sequence. Camera envelopes and effect envelopes present the impact. A cosmetic hitstop may intentionally hold some presentation while the server continues evaluating valid events. The design must say which clocks pause and which do not. Otherwise, an optimization can accidentally extend control locks or let the camera recover before the strike is visible.

Avoid expressing a duration as “wait six frames” unless the effect is intentionally frame-count based and its frame-rate consequences are accepted. A time-based envelope should evaluate its position from a declared start time and duration, then clamp or finish according to policy. Incrementing a counter by an assumed 1/60 does not make the envelope time-based. Conversely, blindly substituting simulation delta for presentation time can be wrong when the engine's simulation step differs from wall-clock frame spacing.

## Concrete timing exercise

Create a synthetic schedule with regular frames, a single long frame at contact, and several uneven frames during recovery. Evaluate the same proposed camera envelope against all three. Check the time of peak displacement, final restoration and total duration. This mathematical exercise can identify a bad accumulator, but it cannot reproduce actual Roblox rendering or network behavior. The current batch does not claim to have run that camera experiment in Studio.

For a future authorized capture, record the baseline and candidate on the same device, graphics quality, scene and camera. Examine median and tail frame times, the worst visible hitch, and the action's temporal landmarks. A lower average CPU cost is not enough if deferred work now lands on the impact frame. Likewise, spreading work over several frames is not automatically safe if the effect requires all of its layers before the reveal.

Suppose a heavy setup task constructs every hit-spark attachment on the exact contact callback. Moving preparation earlier may help, but only if preparation belongs to a bounded activation and cancellation releases it. Prebuilding all effects for every hero at join could exchange one hitch for worse memory and loading. Choose the smallest preparation window supported by the move's anticipation and expected concurrency.

## Quality-preserving acceptance

Agree on the visual invariants before optimizing: contact remains aligned to the striking pose; anticipation stays readable; camera recoil does not obscure the target; aftermath decays deliberately; input recovery matches the approved control rule. The present M1 recovery preference is 1.1 seconds. Do not shorten or lengthen gameplay recovery simply to make a performance chart look better.

A candidate should reduce the identified cost without moving it into another critical interval or increasing persistent memory beyond the declared budget. Compare the same number of simultaneous actions and include the worst useful camera angle. Record thermal state and other obvious environmental differences when testing mobile hardware. A single unusually fast run is not sufficient evidence for a claimed improvement.

Failure signatures include slower animation on low FPS, an impact flash appearing after the fist has recoiled, a camera that never fully returns after a hitch, and periodic spikes hidden by a good average. A clean animation clip can still suffer from these runtime timing problems. Keep the correction narrow: clock handling, work placement or ownership, according to evidence.

## Claude task prompt

“For this move, label authority, animation, camera and effect clocks. State which presentation elements pause during hitstop. Compare the baseline and candidate around contact and recovery using frame times, not only average FPS. Preserve the directed rhythm and current control timing. Report unmeasured device behavior instead of estimating a performance win.”

Related: [EP03 R6 twitch from competing pose writers](EP03%20R6%20twitch%20from%20competing%20pose%20writers.md), [EP05 Directed jump arcs without global gravity changes](EP05%20Directed%20jump%20arcs%20without%20global%20gravity%20changes.md), [EP07 Nonmesh effects and screen coverage budgets](EP07%20Nonmesh%20effects%20and%20screen%20coverage%20budgets.md), [EP11 Diagnostic traces with honest coverage](EP11%20Diagnostic%20traces%20with%20honest%20coverage.md), [Batch index](INDEX.md)
