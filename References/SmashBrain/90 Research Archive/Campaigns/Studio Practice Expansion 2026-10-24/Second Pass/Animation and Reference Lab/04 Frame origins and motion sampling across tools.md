---
title: "04 Frame origins and motion sampling across tools"
tags: [smash-universe, research, animation, studio-practice, second-pass]
date: 2026-10-24
---

# 04 Frame origins and motion sampling across tools

Related: [Lab index](INDEX.md) | [02 Rigid six-part export and reimport evidence](02%20Rigid%20six-part%20export%20and%20reimport%20evidence.md) | [03 Bone axes are part of the reference contract](03%20Bone%20axes%20are%20part%20of%20the%20reference%20contract.md) | [15 Non-mesh force cues across cutscene camera changes](15%20Non-mesh%20force%20cues%20across%20cutscene%20camera%20changes.md)

## Observed transfer behavior

The rigid-six lab starts at Blender frame one at twenty-four frames per second. Its GLB reimport produces a range beginning at zero. Mapping imported frame zero to source frame one yielded a matching nine-sample trajectory. Comparing identical integer labels would instead compare different moments. The recorded offset is part of the result, not a convenient correction hidden after a failed test.

Time has several independent properties: the origin, the sampling frequency, the playback rate, the duration, and event placement. An exporter may change one without changing the others. A clip that is one second long can still move a contact event by one frame. A short error matters when a hand must meet a target, a foot must land, or a trail must begin after anticipation.

## The exchange clock sheet

For each exported action, write the source start and end, inclusive or exclusive interpretation, source frames per second, actual sampled timestamps, destination start and end, and time mapping. Represent events in seconds as well as authoring frames. Explicitly distinguish the frame at which a pose exists from the interval over which it is held.

Use diagnostic events with known separation. For example, begin a root displacement, raise one arm later, and settle after a third distinct interval. If all three arrive equally early, the origin may be wrong. If the error grows over time, the rate or duration may be wrong. If only the arm differs, suspect channel selection or interpolation rather than the global clock.

The lab uses linear keys and integer-frame export sampling. That simplifies the numerical test but does not validate all production interpolation. A fast smear can live between inspected integer frames; a constraint can produce a nonlinear excursion between keys. Sample around critical events more densely, especially where contact changes, curves overshoot, or a cut hides motion.

## Animation versus gameplay events

Treat a visible strike, an authoritative damage decision, a sound cue, a camera accent, and a particle burst as related events with distinct responsibilities. Do not use a pretty imported pose as proof that the server applied damage at the intended moment. Conversely, a correct damage time does not guarantee that the camera shows contact.

For an Eclipse handoff, record the actual supported exchange format and installed version before relying on any transfer recipe. Recheck marker names and times after import. Keep runtime gameplay tests separate from this Blender-only experiment. Do not infer Eclipse behavior from GLB success or from a tutorial using another editor version.

## Failure drill

Intentionally introduce a one-frame offset in a disposable review action. Ask Claude to locate the error using both the timeline and visible contact. Then introduce a rate mismatch and compare the symptom. A useful assistant should distinguish constant phase error from accumulating drift and should preserve a report of the correction. Blindly stretching the clip until one frame looks right can break every later beat.


<!-- studio-second-pass-20261024-peer -->
Applied connection: [Marker contracts after a clip revision](../Engineering%20Exercises/08%20Animation%20marker%20contracts%20after%20clip%20revision.md).
<!-- /studio-second-pass-20261024-peer -->
