---
title: "A sparse atlas can omit the moving head endpoint"
date: 2026-10-16
tags: [vfx, motion, trail, offline-experiment]
status: offline-tested-runtime-untested
---

# A sparse atlas can omit the moving head endpoint

The sixteen-cell atlas does not capture the head's final visible arrival, even though the source path reaches its endpoint correctly. Its last visible-head sample is at 0.675 seconds. The next stored cell is at 0.750, after the head has disappeared. The actual stop at 0.700 and the entire forty-millisecond fade lie between those samples. This is a specific temporal omission in the new moving experiment, not a claim that the path formula or file export failed.

The targeted comparison evaluates direct analytic images at 0.675, 0.700, 0.720, 0.740 and 0.750 seconds. The source head moves from approximately (201.25,130.45) to (211,139), then fades at that final position. At 0.720 its scalar head alpha is about one half; at 0.740 it is zero. The saved strip makes the end position and fade observable independently of the coarse atlas. These are additional original diagnostic evaluations, not downloaded reference frames.

The second row uses a declared equal-duration hard-hold policy for the exported cells. It retains the 0.675 image until 0.750. Consequently the head remains fully visible at its earlier position at times when the analytic source has already reached the endpoint or vanished. At 0.750 the held image changes to a headless residue frame. The blue history continues in that next cell, separating the missing head from cleanup of the entire effect. That policy introduces both a positional lag and a missing fade. The result is an offline reconstruction comparison, not a recording of native Roblox flipbook playback.

This failure sits beside successful structural checks. Each atlas is 1024 pixels square, containing sixteen native 240-pixel RGBA payloads in 256-pixel cells with eight-pixel transparent gutters. The independent reader reopens the files, compares every cropped payload with its native frame, verifies hashes and rejects swapped cells, gutter contamination and truncation. A fresh process reproduces all thirty-two decoded frame images. Those results establish a correct packaging relationship while leaving the source-to-playback omission unresolved.

An export review should therefore ask two independent questions: did the file contain the intended samples, and were those samples sufficient for the intended event? Increasing image resolution would not insert the omitted stop time. Candidate revisions include denser temporal sampling, deliberately retiming the stop onto a stored sample, or changing the runtime representation so the source head moves independently of the residual texture. None was implemented here, and each should be tested while holding the other decisions fixed.

The native images also retain display limitations. Transparent borders and gutters do not prove freedom from GPU mip artifacts, and the normal-alpha diagnostic backgrounds do not establish an engine's blend result. No continuous sequence was watched in this lane; the evidence is targeted still inspection and executed numeric/file checks. For an AI author, require a final-arrival witness and a disappearance witness before approving a low-frame-count export. A valid atlas can remain an incomplete account of the event, and the acceptance record should make that visible instead of treating export success as finished animation.

Evidence: [Stop and playback comparison](Artifacts/stop-clock-comparison.png) · [Stop clock measurements](Artifacts/stop-clock-probe.json) · [Independent export checks](Artifacts/independent-audit.json)

Related: [Changing trail persistence does not change the source journey](Changing%20trail%20persistence%20does%20not%20change%20the%20source%20journey.md) · [A retained contact peak can still arrive late](../Phase-preserving%20VFX%20lab/A%20retained%20contact%20peak%20can%20still%20arrive%20late.md)
