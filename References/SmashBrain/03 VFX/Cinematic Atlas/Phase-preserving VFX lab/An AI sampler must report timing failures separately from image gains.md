---
title: "An AI sampler must report timing failures separately from image gains"
date: 2026-10-16
tags: [vfx, sampling, timing, offline-experiment]
status: offline-tested-runtime-untested
---

# An AI sampler must report timing failures separately from image gains

The useful AI task in this experiment was not to invent a more impressive looking screenshot. It was to expose a narrow failure in an authored effect, change one sampling decision, and report what improved and what did not. The uniform sequence stores a weak late contact image. Selecting the earlier peak yields a stronger gold star, but the same equal-duration player presents it late. This is exactly the kind of mixed result an automated assistant must be allowed to report without turning the best still into a general success claim.

An executable brief should begin with the protected inputs: image-generation parameters, seed, geometry, layer colors, source duration, cell count and native resolution. Permit only a chosen capture timestamp to change. Require the assistant to state which image channels and layers can nevertheless change when it samples a different time. In this case, the cyan primary is brighter and the orange aftermath is younger as well as the gold accent being stronger. The source remains fixed, but the full image state is not isolated to a single visual layer.

Next specify separate acceptance questions. Did the stored cells retain the selected accent-envelope threshold? When does that cell begin under the declared playback policy? How long is the high state held? Is the beginning and ending clean? Are the files internally consistent? The current run answers these with different results: capture succeeds, equal-dwell timing shifts the peak by 60.25 milliseconds, source-timed holding exaggerates its duration, cleanup remains blank, and export checks pass. Collapsing these answers into one quality score would discard the most useful information.

The visual request should name the evidence to inspect. Compare both source schedules around contact on dark and light backgrounds. Then compare direct analytic images, equal-dwell uniform capture, equal-dwell phase capture and source-timed phase capture at matching display times. Inspect the labels as well as the pictures, because a source timestamp and a display timestamp can look deceptively similar. The saved sheets support the recorded differences; they do not establish continuous motion quality, player perception or actual frame traversal inside Roblox.

Ask the assistant to propose the next intervention only after classifying the failure. A separate accent layer with its own age could be a future experiment, but this campaign did not implement that controller. Broadening the source envelope would be a design revision, not preservation of the original cue. Increasing temporal samples could reduce omission while consuming a different texture budget. Changing colors might help the bright background but would not resolve the clock mismatch. Keeping those choices distinct makes each later comparison interpretable.

Finally, require an evidence manifest and an honest stopping condition. The assistant should preserve failed comparisons, record current documentation scope, and mark runtime integration untested. This brief cannot authorize ordinary attacks to freeze, anchor, drag or deny another player's input; the G-only rule still governs game behavior. Approved locomotion and UI remain outside this offline work. The completed deliverable is a reproducible authoring experiment with a diagnosed tradeoff, not a trained model, a finished combat effect or a claim that a passing file audit eliminates bugs.

Evidence: [Authoring experiment source](Artifacts/phase_lab.py) · [Experiment measurements](Artifacts/experiment.json) · [Evidence manifest](Artifacts/evidence-manifest.json)

Related: [Crossfading samples cannot recover an omitted envelope peak](Crossfading%20samples%20cannot%20recover%20an%20omitted%20envelope%20peak.md) · [Capture timestamps and playback clocks are different contracts](Capture%20timestamps%20and%20playback%20clocks%20are%20different%20contracts.md) · [A contact-looking image is not a verified runtime hit](../Directional%20VFX%20lab/A%20contact-looking%20image%20is%20not%20a%20verified%20runtime%20hit.md)

## Executed density follow-up

[Random animation probes can miss a known brief failure](../../../02%20R6%20Animation/Cinematic%20Atlas/Dense%20motion%20bake%20lab/Random%20animation%20probes%20can%20miss%20a%20known%20brief%20failure.md) extends this question with saved raw and corrected artifacts, finite-grid probes and explicitly retained failed expectations.
