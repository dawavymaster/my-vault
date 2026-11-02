---
title: "Disposable Blender interchange witness guide"
date: 2026-10-25
tags: [smashbrain, engineering, blender, diagnostic]
review_state: executed-isolated-background-blender
---

# Disposable Blender interchange witness guide

The original [fixture](blender_interchange_witness.py) ran in a separate background Blender 4.4.3 process using factory startup and disabled automatic script execution. It did not connect to Studio, Eclipse or the interactive Blender document. It creates rigid blocks and helper empties, not a production R6 rig. Files are written only under the supplied new output folder; nonempty folders are rejected.

## Reproduction boundary

Use the verified Blender binary at `C:/Program Files/Blender Foundation/Blender 4.4/blender.exe` with `--background --factory-startup --disable-autoexec --python-exit-code 1 --python`, the fixture path, then `--` and a new absolute output directory. Do not open a production file or run it inside the live Blender connector. The fixture is specific to the installed operator properties and checks version 4.4.3. A different build requires a separate reviewed receipt rather than silently reusing these results.

The source range is 11–71. Root position and rotation are nonidentity and animated. A world-space Copy Location constraint separates authored channels from evaluated motion. A pulse occurs at 24.5 between equal integer-frame endpoints. Evaluated world vertices are compared at ten declared source labels: 11, 18, 24, 24.25, 24.5, 24.75, 25, 41, 55 and 71. Destination mapping subtracts the declared origin; no spatial or temporal best-fit alignment is applied.

The script saves each source blend at the constraint-check frame (41, or 164 for the dense case), before creating its evidence camera. Destination blends are saved after the half-frame render. Therefore opening both files and comparing their current default frames is not a valid comparison. Set the declared corresponding times explicitly. The retained PNGs already use matching diagnostic moments and the same camera construction; they do not depend on the source blend storing that camera.

Three cases use 30/base1, 30/base1.001, and a fourfold timeline at 120/base1. All use scene-mode sampled GLB export, step1, selected objects, baking, Y-up export and sliding to zero. The GLB reader decodes actual float time accessors. It is a bounded fixture reader, not a hardened importer for arbitrary third-party files.

## Results and interpretation

- [v3 execution receipt](BlenderEvidence/session004-v3/results.json): 12 assertions passed, including expected detection of timing and sampling discrepancies. This does not approve the baseline export.
- [Integer-rate comparison](BlenderEvidence/session004-v3/integer-rate-comparison.json): sampled integer geometry error approximately 1.019e-6 units, but half-frame pulse discrepancy approximately 1 unit.
- [Fractional-rate comparison](BlenderEvidence/session004-v3/fractional-rate-comparison.json): geometry still agrees at integer samples while encoded duration is 1.998001933 seconds versus native-helper 2.002 seconds.
- [Dense-timebase comparison](BlenderEvidence/session004-v3/dense-timebase-comparison.json): declared quarter samples agree to approximately 1.019e-6 units with the intended two-second duration.
- [v2 retained failure](BlenderEvidence/session004-v2/results.json) and [its exact script](BlenderEvidence/session004-v2/witness-source.py): the original nonpulse subframe equality expectation failed by approximately 0.01823 units. v3 reports that discrepancy and its reduction instead of changing the baseline tolerance.

The v1 attempt has only an incomplete saved source and no completed report. Its console exception was not retained; v2/v3 explicitly handle an absent world by creating a disposable world. It is not counted as a completed run. Source and destination blend files and six renders are retained for each completed run. Three v3 images were visually inspected, not all images or continuous animation.

A separate [read-only rotation probe](blender_rotation_probe.py) opened saved v3 source/destination scenes in another background process, without saving. Its [three assertions passed](../Records/session004-rotation-probe.json): the single-axis source follows the spherical control, destination follows normalized component interpolation, and midpoint agreement conceals quarter-sample differences. See the [specific rotation study](../EP34%20Quaternion%20midpoints%20can%20hide%20destination%20spacing%20changes.md) for its narrow limits.

The additional [GLB channel probe](glb_channel_probe.py) uses Python’s standard library to decode the actual shoulder rotation channel. Its [four assertions passed](../Records/session004-glb-channel-probe.json), checking encoded endpoints, bracketing times and the two interpolation controls against observed source/destination angles. This is a bounded reader for the known fixture, not a general file validator. It performs no engine operation.

## Actual visual review

[Baseline source half-frame](BlenderEvidence/session004-v3/integer-rate-source-half.png), [baseline destination half-frame](BlenderEvidence/session004-v3/integer-rate-destination-half.png), and [dense destination half-frame](BlenderEvidence/session004-v3/dense-timebase-destination-half.png) show the magenta pulse’s position difference and recovery. No artistic approval, audio review, performance benchmark, Eclipse operation or Roblox parity claim follows from these stills.

Related: [Time boundary](../EP29%20Matched%20roundtrips%20can%20conceal%20encoded%20time%20errors.md), [Subframe witness](../EP31%20Integer%20frame%20agreement%20misses%20subframe%20accents.md), [Receipt limits](../EP33%20Evidence%20receipts%20and%20limits%20for%20destination%20animation.md), [Batch index](../INDEX.md).
