---
title: "Crossfading samples cannot recover an omitted envelope peak"
date: 2026-10-16
tags: [vfx, sampling, timing, offline-experiment]
status: offline-tested-runtime-untested
---

# Crossfading samples cannot recover an omitted envelope peak

Blending can soften a transition between stored images, but it cannot recover information that neither image contains. The relevant observation here is narrow: the uniform atlas never samples the short contact accent near its strongest value. Its maximum sampled scalar envelope is about 0.56893, while the analytic source reaches about 0.91141. The discrepancy occurs before any texture import. A softer transition between those captured values would not, by itself, recreate the omitted source maximum.

Consider a diagnostic envelope crossfade between two sampled values, a and b. At blend weight w between zero and one, the value is (1-w)a + wb. That result stays between the two endpoints. Applying the same argument to every adjacent pair means the blended envelope cannot exceed the largest value that was stored. The authoring script checks the pair surrounding the missing peak across 101 weights. This verifies a simple property of the specified scalar model; it does not measure a Roblox shader or assume which color space an engine uses internally.

The current official API documentation describes FlipbookBlendFrames as a linear crossfade between frames. That motivates the production question, but the mathematical illustration here remains an offline envelope test. Texture alpha, emitter transparency, tint, background and frame compositing can affect the observed image. A global brightness change or additive overlap could make a screen region brighter without restoring the original event's timing or shape. Do not substitute a brightness observation for proof that the original contact cue has been reconstructed.

The revised cell contains the stronger peak, so it removes this particular amplitude ceiling from the stored samples. It does not remove the scheduling problem. In equal-dwell playback, the strong cell still starts at 0.525 seconds, after its 0.46475-second source moment. Crossfading toward that cell could change when some of its appearance becomes visible, but that would require a declared blend policy and inspection of the resulting sequence. The campaign did not render an engine crossfade or claim that enabling a property solves the delay.

There is also a spatial concern when neighboring cells contain different shapes or positions. A blend between moving streaks can show two partial silhouettes rather than one correctly positioned streak. That is a proposed risk to inspect, not an artifact demonstrated by the current sheets, which use hard sample-and-hold. The appropriate next experiment would preserve the capture schedule and compare a named blending policy against direct analytic frames at matching times. Changing the source timing, shape and blending simultaneously would make the diagnosis ambiguous.

An AI authoring request should therefore ask what is missing from the samples before requesting smoother playback. Require the assistant to identify the omitted phase, list the available endpoint values, and explain what its proposed interpolation can and cannot create. If the change intentionally broadens or exaggerates an accent, label that as redesign. Preserve the original source and compare the chosen revision at the same contact clock. The present result is an argument for diagnosing information loss, not a recommendation to reject all crossfading or to make every visual transition abrupt.

Evidence: [Executed envelope checks](Artifacts/experiment.json) · [Current FlipbookBlendFrames documentation](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#FlipbookBlendFrames)

Related: [Capture timestamps and playback clocks are different contracts](Capture%20timestamps%20and%20playback%20clocks%20are%20different%20contracts.md) · [An AI sampler must report timing failures separately from image gains](An%20AI%20sampler%20must%20report%20timing%20failures%20separately%20from%20image%20gains.md)
