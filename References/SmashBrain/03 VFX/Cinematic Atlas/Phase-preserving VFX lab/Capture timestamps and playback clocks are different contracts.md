---
title: "Capture timestamps and playback clocks are different contracts"
date: 2026-10-16
tags: [vfx, sampling, timing, offline-experiment]
status: offline-tested-runtime-untested
---

# Capture timestamps and playback clocks are different contracts

A PNG atlas stores images arranged in cells; the source times used to create those images are a separate authoring contract. This experiment makes that separation visible by leaving fifteen cells alone and replacing one capture timestamp. Both atlas files have the same size, grid and number of cells. A consumer that sees only the texture cannot infer that one cell was sampled early to preserve a contact peak. The schedule must travel with the texture in an inspectable manifest, even if the target renderer cannot directly execute that schedule.

The uniform source times increase in 75-millisecond steps. The phase-aware schedule changes index seven from 0.525 to 0.46475 seconds while retaining index six at 0.450 and index eight at 0.600. Consequently, the interval before the revised cell is 14.75 milliseconds and the interval after it is 135.25 milliseconds. These intervals describe source coverage. They do not automatically describe the dwell duration assigned by a runtime or video player. Keeping those two arrays separate prevents an exporter from silently changing the meaning of time.

The current official ParticleEmitter source documentation describes OneShot as traversing the cells once over the particle lifetime with equal allocation; FlipbookFramerate does not apply in that mode. It also documents optional frame crossfading and random starting frames. These are source-backed capability descriptions, not tests conducted in this campaign. The offline equal-dwell model is deliberately simple and is not presented as an exact reconstruction of engine interpolation, update boundaries or texture filtering.

The experiment's 1.2-second, sixteen-cell model gives each cell 0.075 seconds. Under that model, both source schedules show index seven at 0.525 seconds. A separate diagnostic honors source timestamps using sample-and-hold. It starts the revised peak at 0.46475 seconds and leaves it unchanged until 0.600. This explains why a phase-aware atlas can look more complete as a contact sheet but still distort time when played. Even honoring nonuniform starts is insufficient if the intervals between those starts contain important continuous change.

For a later integration trial, choose the target temporal contract before producing final artwork. If all cells must have equal duration, either author against that constraint, deliberately retime the effect, or use enough regular samples to retain the necessary event. If a custom controller is proposed, specify its time lookup, interpolation, boundary behavior and cleanup. Do not assume a texture property accepts arbitrary per-cell timestamps merely because an offline JSON file contains them. No custom runtime controller was created in this study.

The inspection check should include a table containing source time, display start, display end and event phase for each important cell. Compare that table with rendered observations around arrival, peak and disappearance. Explicitly label a deliberate retiming choice rather than describing it as preservation of the original timing. A future test must also address lifetime variation, start randomization and cancellation, because they can alter when the viewer sees a cue. Those are open integration requirements, not inferred successes from an atlas that passes file validation.

Evidence: [Uniform capture schedule](Artifacts/schedule-uniform.json) · [Phase-aware capture schedule](Artifacts/schedule-phase.json) · [Official ParticleEmitter source](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ParticleEmitter.yaml)

Related: [A retained contact peak can still arrive late](A%20retained%20contact%20peak%20can%20still%20arrive%20late.md) · [Sparse flipbook cells can miss the event that justified the texture](../Directional%20VFX%20lab/Sparse%20flipbook%20cells%20can%20miss%20the%20event%20that%20justified%20the%20texture.md)
