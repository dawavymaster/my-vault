---
title: "Eclipse producer source-function witness guide"
date: 2026-10-25
tags: [smashbrain, eclipse, engineering, diagnostic]
review_state: executed-isolated-source-functions
---

# Eclipse producer source-function witness guide

The [original harness](eclipse_sampling_witness.py) selects reviewed function definitions from four creator-source snapshots using Python AST. It executes them only in a separate background Blender 4.4.3 factory scene. Original package initialization, registration and transport modules are not executed; no connection server or credentials are used. The fake session string belongs only to the in-memory fixture.

Source tag v1.5.16 resolves to commit `7a55be9f5cd29d6279c1fd65e05ae5777ee18c41`, the same implementation already recorded in the earlier directed-production work. The new contribution is producer-stage execution, not a claimed version upgrade. [Snapshot provenance](BridgeEvidence/session005-source/provenance.json) records the fetched file identities. The LICENSE lookup at this tag returned 404; no redistribution license is asserted and these research snapshots are not an installation package.

## Actual cases

- A midpoint pulse is detected by adaptive refinement; its sampled peak is 1 unit.
- An off-grid pulse is missed by sampled transforms but its raw fractional key remains in curve metadata. The destination consumer was not tested.
- A moving driver-only camera has no discovered authored frames and produces only frame 0 despite the scene range11â€“71.
- A reversed, repeated, scaled NLA strip yields discovered scene times 100, 114, 120, 134, 140.
- A static lens change alters FOV without changing the digest; an output-width positive control changes it.
- Superseded-session and injected-exception cases clear pending work and preserve the prior playhead.

The [v2 receipt](BridgeEvidence/session005-v2/results.json) contains 16 passing diagnostic assertions, actual clock properties and source hashes. Some passing assertions deliberately detect limitations; they do not approve a production export. The [retained v1 receipt](BridgeEvidence/session005-v1/results.json) and [its exact harness](BridgeEvidence/session005-v1/witness-source.py) have 12 passing assertions but use the coarse scheduling clock for elapsed measurements. Version 2 measures step duration with perf_counter and adds lifecycle cases; upstream functions remain unchanged.

The separate [scalar curve harness](eclipse_curve_witness.py) compares actual Blender evaluation with an independent cubic reconstruction. Its [seven assertions passed](../Records/session005-curve-witness.json): full, clipped and retimed crossing-handle cases, refusal of an interval across another key, and metadata coverage for an ordinary action, a modifier and NLA. See the [curve study](../EP41%20Scalar%20curve%20handles%20need%20their%20own%20transfer%20witness.md). This remains a component test, not destination playback.

The [off-grid take](BridgeEvidence/session005-v2/off-grid-take.json) is an actual custom producer dictionary generated from the fixture. It was not sent to Eclipse or imported into Studio. It contains samples and curve metadata; inspect both before claiming information loss.

## Reproduction

Use the verified Blender 4.4 binary with `--background --factory-startup --disable-autoexec --python-exit-code 1 --python` and the absolute harness path. The current harness refuses an existing versioned output folder. Preserve prior evidence and review a new output version before rerunning. Do not load this through the interactive Blender connector or register the addon.

The AST loader defines selected functions in a controlled package namespace. Defining a function does not mean every function body was exercised. The receipt lists loaded definitions; the named cases and assertions describe actual calls. Some unused helper definitions have relative imports, but their routes were not invoked.

No production rig, modeled body, artistic animation, rendered preview, audio, GPU capture or installed Eclipse interaction occurred. Preserve current rigid R6, no invented knees, BZ1/flying locomotion and scoped gameplay rules when extending the witness.

Related: [Route distinction](../EP35%20The%20Eclipse%20companion%20take%20is%20not%20a%20glTF%20export.md), [Curve metadata](../EP36%20Adaptive%20samples%20and%20surviving%20curve%20metadata.md), [Cache controls](../EP39%20Cache%20signatures%20need%20dependency-specific%20negative%20controls.md), [Budget and cleanup](../EP40%20Cooperative%20bake%20budgets%20and%20failure%20cleanup.md), [Batch index](../INDEX.md).
