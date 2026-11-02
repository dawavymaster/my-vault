---
title: "An AI moving-effect brief needs four separate clocks"
date: 2026-10-16
tags: [vfx, motion, trail, offline-experiment]
status: offline-tested-runtime-untested
---

# An AI moving-effect brief needs four separate clocks

A useful authoring request for this effect distinguishes four clocks: source travel, segment birth, segment age and exported playback. The cyan head follows source time along its path. Blue marks are born on a fixed cadence. Each mark fades and narrows according to its own age. The atlas stores selected images that a later playback policy may display at different times. Asking an assistant to make a streak longer or smoother without naming the responsible clock invites a change that improves one still while damaging the intended sequence.

The acceptance brief for this experiment starts with protected inputs. Keep the path points, source start and stop, head fade, emission step, seed, drift rule, colors, native resolution and capture times unchanged. Compare only a short and a long segment lifetime. Require an explicit parameter diff and a head-only comparison. The executed test confirms one differing input and pixel-identical head images at matched diagnostic times. It also reports that normalized age makes width and opacity persist longer, so the visible consequences are broader than a longer geometric footprint.

Next require a birth ledger rather than a total particle count alone. The ledger should identify each segment, its source time, original positions, independent motion and expiry. Ask the assistant to evaluate a stopped-source image so residual movement can be distinguished from continued object travel. For this lab, the long residue remains after the cyan head disappears. The image reveals a segmented chain rather than a smooth ribbon. That observation must survive into the report even if a more flattering crop or background could make the shape look cleaner.

The timing review needs adversarial examples. The synthetic twenty-four-hertz, sixty-hertz and irregular update clocks preserve all twenty-four scheduled births when the loop catches up by identity and source time. A one-birth-per-update control changes the count. Yet catch-up still processes some births late, and no engine backdating feature was tested. Separately, the hard-held atlas misses the final visible head position and fade. The assistant should report these failures in their own terms instead of converting the passing count and hash checks into a broad claim of frame-rate independence.

Ask for the next revision to address one diagnosed problem. A continuity study might hold lifetime fixed and change the drift or segment-joining policy. A temporal export study might preserve the renderer and alter capture density. A bright-background study might preserve geometry and timing while changing a color choice. These are distinct experiments. The current package does not perform them or claim a universal winning configuration. It provides reproducible baselines so a later improvement can be attributed to a specific decision.

Finally, define the delivery boundary. Include editable scripts, parameter files, native images, atlases, diagnostic sheets, source-reading scope and an independent export report. Identify original generated media separately from external references and retain the weak result alongside the useful one. Keep engine upload, performance, three-dimensional orientation, collision, damage and networking untested until separately executed. For SMASH Universe, approved locomotion and UI remain protected and ordinary moves gain no control denial through visual authoring. This is a practical way for an AI assistant to contribute inspectable production evidence without pretending that an offline prototype is a polished runtime effect.

Evidence: [Editable moving-effect source](Artifacts/moving_lab.py) · [All evidence and limits](Artifacts/evidence-manifest.json) · [Synthetic update clocks](Artifacts/independent-audit.json)

Related: [Emission cadence belongs to effect time rather than update count](Emission%20cadence%20belongs%20to%20effect%20time%20rather%20than%20update%20count.md) · [A sparse atlas can omit the moving head endpoint](A%20sparse%20atlas%20can%20omit%20the%20moving%20head%20endpoint.md) · [An AI sampler must report timing failures separately from image gains](../Phase-preserving%20VFX%20lab/An%20AI%20sampler%20must%20report%20timing%20failures%20separately%20from%20image%20gains.md)
