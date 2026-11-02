---
title: "Frame interval and support-contact evidence guide"
date: 2026-10-25
tags: [smashbrain, engineering, tools, performance, contact]
review_state: original-offline-artifact-and-synthetic-tests
---

# Frame interval and support-contact evidence guide

[presentation_evidence.py](presentation_evidence.py) is an original standard-library diagnostic. It imports the existing local rigid-transform helper from [camera_space_witness.py](camera_space_witness.py). Neither file connects to Roblox or Blender. It summarizes declared input and generates fixed synthetic witnesses; it does not collect actual frames, pose samples or GPU data.

## Executed scope

The [test suite](test_presentation_evidence.py) covers throughput versus arithmetic instantaneous FPS, nearest-rank p99 hiding a rare hitch, budget-time versus excess-time distinctions, phase maxima, sequence gaps, matching comparison conditions, support-relative contact, interior slide, absolute height error, changed proxy/surface identity, units, invalid values and bounded JSON input.

Two useful negative controls are explicit. Ninety-nine 10 ms frames and one 100 ms frame have a nearest-rank p99 of 10 ms, while the maximum remains 100 ms. A point that slides outward and back can have zero endpoint displacement but positive interior excursion. Another fixture holds a point on a translating and rotating support surface: changing world coordinates are correctly not treated as a slip in the surface frame.

[Session 003 test output](../Records/session003-test-output.txt) and [synthetic witness output](../Records/session003-witness.json) record the actual offline execution. No quality verdict or statistical-significance conclusion is generated.

Reusable inputs are [steady intervals](Fixtures/session003_frames_steady.json), [one rare hitch](Fixtures/session003_frames_rare_hitch.json), [a moving-surface hold](Fixtures/session003_contact_surface_hold.json) and [an interior slide](Fixtures/session003_contact_interior_slide.json). All four are explicitly synthetic, with no scene, video or engine capture implied.

The actual file-input commands were also executed: [paired interval comparison](../Records/session003-cli-comparison.json), [moving-surface result](../Records/session003-cli-surface-hold.json), [interior-slide result](../Records/session003-cli-interior-slide.json). Their receipts identify the exact synthetic input bytes. A worse maximum with unchanged p99 in the paired example illustrates why one percentile cannot approve a candidate.

## Run using an existing Python interpreter

```text
python -B -m unittest discover -s . -p "test_presentation_evidence.py" -v
python -B presentation_evidence.py
python -B presentation_evidence.py --input capture.json
python -B presentation_evidence.py --input baseline.json --compare candidate.json
```

Run from this Tools folder, or use absolute script/input paths. The no-argument invocation generates the fixed synthetic witnesses. The optional input route accepts a local JSON file only and performs no network or engine operation. The installed interpreter used here is Python 3.12.10; no packages were installed.

## Frame interval schema

Use integer `schema_version: 1`, `kind: frame_intervals`, a nonempty `capture_id`, `evidence_state` of `synthetic` or `unverified-import`, a positive declared `budget_ms`, and `samples`. Each sample requires a nonnegative integer `sequence`, positive finite `duration_ms`, and a `phase` label. Sequences must be contiguous; the tool refuses to sort or repair missing frames silently. A capture can begin at a nonzero sequence number.

Required context strings are `device`, `viewport`, `graphics_quality`, `scenario`, `camera`, `workload`, `capture_method`, `interval_basis`, `interval_assignment` and `warmup_policy`. A comparison rejects a mismatch in those declarations, budget or evidence state. A matching string is not independent verification. Different sample counts and durations remain visible and need experimental justification.

Interval basis must be `presented-frame-spacing`, `render-callback-spacing` or `synthetic-frame-spacing`; the last requires synthetic evidence. Assignment must be `ending-at-sample` or `starting-at-sample`. CPU/GPU work durations are refused as an interval basis. Callback captures report cadence in Hz and leave `throughput_fps` null, because callback frequency does not establish displayed FPS.

Durations must already be milliseconds representing the declared interval. Never paste an uncalibrated API counter into that field. The tool reports rate from total duration, explicit nearest-rank quantiles, maximum, over-budget interval count, elapsed time in those intervals, excess time and phase maxima. It deliberately labels arithmetic instantaneous rate as a bias demonstration, not the headline rate.

## Support-contact schema

Use integer `schema_version: 1`, `kind: support_contact`, `units: studs`, `surface_frame: rigid-local-y-up`, capture/subject/proxy/surface identities, a nonnegative integer `subject_generation`, a support-interval description, expected local contact height and samples. Each sample contains increasing `time_s`, matching identities/generation, a rigid surface pose (`position` and row-major `orientation`) and a `world_point` for the same declared proxy. A respawn or actor replacement requires a new interval even if the leg has the same display name.

The pose helper rejects nonfinite input, booleans, reflection, scale and shear. The diagnostic computes local X/Z excursion and path length plus Y-height error. It reports maximum sample gap and sampled tangential speed. Time gaps must be at least one microsecond; this bounds meaningless subnormal divisions without claiming an engine sampling rate.

The tool does not determine whether a support hold, pivot, slip, takeoff or landing is intended. It does not infer an ankle or sole from the blocky R6 body. Split intervals at a proxy or support change, and inspect continuous motion to resolve behavior between samples. Deforming surfaces, arbitrary terrain contact and actual collision are outside this model.

The surface transform must be captured independently from the measured proxy. A reference that simply follows the proxy can manufacture zero relative motion. Identity checks catch declared changes; they cannot authenticate the producer's object selection or derivation.

A single point does not constrain leg orientation or the rest of its contact patch. Zero proxy motion can coexist with an intersecting edge after rotation. Use additional reviewed evidence when the question concerns the whole rigid limb, and never convert a point metric into a blanket footwork-quality verdict.

## Input and evidence limits

Inputs are limited to 8 MiB and 2–20,000 samples; duplicate JSON keys and nonfinite JSON constants are rejected. Numeric bounds belong to this diagnostic, not Roblox platform limits. Imported data remains `unverified-import` because this tool cannot authenticate a collector or recording. Artifacts and hashes establish which local code/report was reviewed, not that a live scene used it.

The command-line result records the exact input bytes' SHA256, resolved file paths, interpreter and implementation/helper hashes. Input hashing uses the same bounded byte buffer that is parsed, avoiding a separate later read being mistaken for the analyzed file. This receipt establishes artifact identity; it cannot verify the producer's labels or turn synthetic data into engine evidence.

Keep any upstream raw capture and preprocessing receipt separately. Contiguous rows can still conceal omissions if a producer filtered and renumbered them before export. The tool does not reconstruct missing data, authenticate the raw collector or validate the reason a sample was excluded.

Related: [Frame statistics](../EP21%20Frame%20statistics%20that%20cannot%20hide%20the%20contact%20hitch.md), [Moving support contact](../EP26%20R6%20support%20contact%20in%20the%20moving%20surface%20frame.md), [Phase timing](../EP27%20Animation%20phase%20timing%20when%20playback%20speed%20changes.md), [Index](../INDEX.md)
